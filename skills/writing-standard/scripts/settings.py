"""The settings of the work skills: the board, the folders, the commands and the rules, with a default for each.

Usage: python3 settings.py          (one line for each value, with where it came from, for an agent to read)
       python3 settings.py --json   (the same values, for a script)

The settings sit in ways-of-working.md, under two headings:

    ## Settings                      a code block of "key: value" lines
    ## Definition of done            a list, one rule to an item. "(can wait)" at the end lets a rule wait on the user

    board: .                         the Backlog.md board: a folder, "." for the open project, or "none"
    papers: .internal                the folder in each project for handoffs, plans, merge docs and reviews
    open: code -r -g {file}:{line}   the command that opens a document for the user
    diff: code -r --diff {before} {after}   the command that shows a change side by side
    notes: annotate list             the command that lists the user's notes on files
    merge: local                     "local" or "pull-request"
    waiting: Waiting on me           the board's column for work that needs the user
    labels: ~/hub/AGENTS.md          the file that gives each project's label, for a board of several projects
    trusted: ~/work/shop, ~/work/api   the projects whose own board the user trusts
    checks-off: spelling, word       the style checks of scan_check.py that do not run, by name, or "none"

The user's own file sets any of them. A project's file, .reader-first/ways-of-working.md, wins over it, but a cloned
repository can hold one. So it sets only "papers", inside the project, "merge", "checks-off", the rules for done, and
"board" as "." or "none". A symbolic link is not followed, and a file with a credential is withheld.

Backlog.md runs a command in a shell when a card moves, if the board or one card names one (onStatusChange). A scan
for it can be fooled, so a board inside a project is used only when the user trusts that project: its main folder is in
"trusted", or its board's path is in "board". The rest comes from the board's own configuration: the prefix
that names a story, where work items live, and the path of this project from the board. Each refused line is printed
as a fault, and never stops it.
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lookup import home_folder, project_root, shown, user_folder  # noqa: E402
from ways_of_working import CREDENTIAL, MAX_BYTES, NAME, parse  # noqa: E402

DEFAULTS = {"board": "", "papers": ".internal", "open": "", "diff": "", "notes": "", "merge": "local", "waiting": "Waiting on me",
            "labels": "", "trusted": "", "checks-off": ""}
# The names that scan_check.py puts before each finding. The fixed ones hold the sources and the links.
STYLE_CHECKS = ("acronym", "bold", "command", "contents", "figure", "length", "list", "name", "number", "page", "project", "pronoun",
                "research", "size", "spelling", "takeaway", "voice", "word")
FIXED_CHECKS = ("cite", "code", "count", "local", "references", "task ID")
DONE = ["Every acceptance criterion passes", "It works in the real environment", "The knowledge base is updated",
        "Any shortcut taken is in the debt register", "Any decision made along the way is in the decision log",
        "The customer, or their proxy, has seen it (can wait)", "We know how we will measure the outcome"]
SETUP_FIRST = ("setup: not run. Offer the `setup` skill once, in one line, then go on with the values below. "
               "Do not offer it again in this session")
NO_REGISTER = {"Any shortcut taken is in the debt register": "Any shortcut taken is named in the code, with its limit",
               "Any decision made along the way is in the decision log": "Any decision made along the way is in a doc"}
FROM_PROJECT = ("board", "papers", "merge", "checks-off")
MERGES = ("local", "pull-request")
BOARD_FILES = ("backlog.config.yml", "backlog/config.yml", "backlog/config.yaml", ".backlog/config.yml",
               ".backlog/config.yaml")                 # the first one wins, as in Backlog.md
PAPERS = ("", "handoff", "merge", "plans", "reviews", "specs", "stress-tests", "session-reports")   # what the skills write
MAX_RULES, MAX_RULE, MAX_FAULTS, MAX_PATH = 20, 300, 10, 200
PLAIN = re.compile(r"[\w.][\w./-]*")                   # no space, no quote, no $, no option dash at the front
SHELL = re.compile(r"[\"$`\\\x00-\x1f]")              # what a shell reads as code inside double quotes
BULLET = re.compile(r"\s*(?:[-*+]|\d+[.)])\s+(?:\[.\]\s+)?(?=\S)")
# One step through a YAML list in brackets: a quoted item, a comment, the closing bracket, or a plain item
ITEM = re.compile(r'"((?:\\.|[^"\\\n])*)"' r"|'((?:''|[^'\n])*)'" r"|#[^\n]*|(\])|([^\s,\[\]#\"'][^,\]\n#]*)")


def read_file(path, faults):
    """The file's text, or "" when it is absent, a symbolic link, unreadable, or holds a credential."""
    if os.path.islink(path.parent) or os.path.islink(path):
        faults.append(f"{path} is a symbolic link, so it was not read")
        return ""
    if not os.path.isfile(path):
        return ""
    try:
        with path.open("rb") as file:
            text = file.read(MAX_BYTES).decode("utf-8", "replace")
    except OSError as error:
        faults.append(f"{path} was not read: {error.strerror}")
        return ""
    if CREDENTIAL.search(text):
        faults.append(f"{path} holds a line that looks like a credential, so it was not read")
        return ""
    return text


def settings_in(text, path, faults):
    """{key: value} from the code block under "## Settings"."""
    block = re.search(r"```[^\n]*\n(.*?)```", parse(text).get("Settings", ""), re.S)
    found = {}
    for line in (block.group(1) if block else "").splitlines():
        key, colon, value = (part.strip() for part in line.partition(":"))
        if not key or key.startswith("#"):
            continue
        if not colon or key not in DEFAULTS:
            faults.append(f"{path}: no setting is named {key[:40]!r}")
        elif value:
            found[key] = f"{found[key]}, {value}" if key == "checks-off" and "none" not in (value, found.get(key, "none")) else value
    line = re.compile(r"(?m)^[ \t]*(?:[-*+] +)?`?checks-off[ \t]*:[ \t]*\S")
    if len(line.findall(text)) > len(line.findall(block.group(1) if block else "")):
        faults.append(f"{path}: checks-off: a line is not in the first code block under '## Settings', so it is not used")
    return found


def rules_in(text, path, faults):
    """The list under "## Definition of done". A rule can wrap onto indented lines."""
    rules = []
    for line in parse(text).get("Definition of done", "").splitlines():
        bullet = BULLET.match(line)
        if bullet:
            rules.append(line[bullet.end():].strip())
        elif rules and re.match(r"\s+\S", line):
            rules[-1] += " " + line.strip()
    if len(rules) > MAX_RULES or any(len(rule) > MAX_RULE for rule in rules):
        faults.append(f"{path}: Definition of done: more than {MAX_RULES} rules, or {MAX_RULE} characters in one, are cut")
    return [rule[:MAX_RULE] for rule in rules[:MAX_RULES]]


def names_in(value):
    return [name.strip() for name in value.split(",") if name.strip()]


def refused(key, value, root, from_project):
    """Why a value is refused, or ""."""
    if key == "merge" and value not in MERGES:
        return f"{value[:40]!r} is not one of {', '.join(MERGES)}"
    if key == "checks-off" and value != "none":
        for name in names_in(value):
            if name in FIXED_CHECKS:
                return f"{name!r} cannot be turned off, so this line is not used. These can: {', '.join(STYLE_CHECKS)}"
            if name not in STYLE_CHECKS:
                return f"no check is named {name[:40]!r}, so this line is not used. The names are {', '.join(STYLE_CHECKS)}"
    if not from_project:
        return ""
    if key not in FROM_PROJECT:
        return "only your own file can set it"
    if key == "board" and value not in (".", "none"):
        return "a project's file can name only its own board, '.', or 'none'"
    if key == "papers":
        parts = Path(value).parts
        if len(value) > MAX_PATH or not PLAIN.fullmatch(value):
            return f"{value[:40]!r} is too long, or holds a character that a shell can read as code"
        if value.startswith("/") or ".." in parts or ".git" in [part.lower() for part in parts]:
            return f"{value!r} is outside the project's own files"
        if any(os.path.islink(root.joinpath(*parts[:n])) for n in range(1, len(parts) + 1)):
            return f"{value!r} goes through a symbolic link"
    return ""


def board_file(folder):
    return next((folder / name for name in BOARD_FILES if os.path.isfile(folder / name)), None)


def scalar(text):
    """One YAML value, without its quotes or its comment."""
    text = text.strip()
    if text[:1] in ("'", '"'):
        return text[1:].partition(text[0])[0]
    return "" if text.startswith("#") else text.partition(" #")[0].strip()


def board_config(path, lists=("projects", "statuses", "types")):
    """{key: value, or list of values} for the name and these lists in a board's configuration file."""
    try:
        with path.open("rb") as file:
            text = file.read(MAX_BYTES).decode("utf-8", "replace")
    except OSError:
        return {}
    got, key = {}, None
    for match in re.finditer(rf"(?m)^({'|'.join(lists)}):[ \t]*\[", text):      # a list in brackets, on one line or more
        items = got[match.group(1)] = []
        for item in ITEM.finditer(text, match.end()):
            if item.group(3):
                break
            value = (re.sub(r"\\(.)", r"\1", item.group(1) or "") or (item.group(2) or "").replace("''", "'")
                     or item.group(4) or "").strip()
            items += [value] if value else []
    for row in text.splitlines():
        head, colon, value = row.partition(":")
        if colon and head == "project_name":
            got[head], key = scalar(value), None
        elif colon and head in lists and head not in got:
            got[head], key = [], head
        elif key and re.match(r"\s*- ", row):
            got[key].append(scalar(row.strip()[2:]))
        elif row.strip() and not row.lstrip().startswith("#"):
            key = None
    return got


def links_out(root, path):
    """True when a path in the project is a link to a place outside it, or into its .git folder."""
    rest = os.path.relpath(os.path.realpath(path), os.path.realpath(root)).split(os.sep)
    return rest[0] == ".." or ".git" in [part.lower() for part in rest]


def full(path, home):
    return home + path[1:] if path.startswith("~/") else path


def distrust(root, main, trusted, home, user_file):
    """Why the board inside this project is not used, or ""."""
    if SHELL.search(str(root)):
        return "this project's path holds a character that a shell can read as code"
    if any(os.path.realpath(full(item.strip(), home)) == str(main) for item in trusted.split(",") if item.strip()):
        return ""
    return (f"the user has not said that they trust the board in {main}. Backlog.md can run a command that a board names, "
            f"so ask the user first. After a yes, add that path to the trusted line under Settings in {user_file}")


def git(root, *args):
    try:
        done = subprocess.run(["git", *args], cwd=root, capture_output=True, encoding="utf-8", errors="surrogateescape")
    except OSError:
        return ""
    return done.stdout.strip() if done.returncode == 0 else ""


def main_checkout(root):
    """The repository's main folder, when root is one of its worktrees. A folder can claim any .git folder as its own,
    so the repository itself must list it."""
    here, common = os.path.realpath(root), git(root, "rev-parse", "--git-common-dir")
    folder = Path(os.path.realpath(root / common)) if common else root
    if folder.name != ".git" or str(folder.parent) == here:
        return Path(here)
    listed = [line[9:] for line in git(folder.parent, "worktree", "list", "--porcelain").splitlines() if line.startswith("worktree ")]
    return folder.parent if here in map(os.path.realpath, listed) else Path(here)


def no_main_folder(root):
    """True in a worktree of a bare repository or of a submodule: git knows no main folder there."""
    own, common = (os.path.realpath(root / (git(root, "rev-parse", name) or ".")) for name in ("--git-dir", "--git-common-dir"))
    return own != common and os.path.basename(common) != ".git"


def project_from_board(board, joined, main):
    """How a card on a separate board names this project's main folder: its folder under the board, or its full path."""
    places = [board / item for item in joined]
    for folder in sorted({place.parent for place in places}):
        try:
            places += sorted(folder.iterdir())
        except OSError:
            continue
    return next((os.path.relpath(p, board) for p in places if os.path.isdir(p) and os.path.realpath(p) == str(main)),
                str(main))


def find_board(asked, root, main, home, why, faults):
    """(the board's folder, its configuration file), or (None, None). why says that the project's own board is not used."""
    if asked == "none":
        return None, None
    own = board_file(root)
    if asked and os.path.normpath(asked) == ".":
        asked = "."
    if asked in ("", "."):
        if own and why:
            faults.append(f"board: {why}")
        return (root, own) if own and not why else (None, None)
    if not asked.startswith(("/", "~/")):
        faults.append(f"board: {asked[:MAX_PATH]} is not a full path, '.' or 'none'")
        return None, None
    board = Path(full(asked, home))
    path = board_file(board)
    if not path:
        faults.append(f"board: no Backlog.md board is at {asked[:MAX_PATH]}")
        return None, None
    if os.path.realpath(board) == str(main) and own:
        return root, own       # the project's own board, by its path: a worktree writes its own copy
    return board, path


def board_facts(board, config, root, main, waiting, why, faults):
    """What the skills need to know about a board, from its own configuration."""
    facts = board_config(config)
    name, columns = facts.get("project_name", ""), facts.get("statuses")
    separate = board != root and str(main) != os.path.realpath(board)
    got = {"board": str(board), "separate": separate, "work_items": "board", "project_from_board": "."}
    if columns and waiting not in columns:
        faults.append(f"board: it has no column named {waiting!r}")
    lacks = [kind for kind in ("epic", "story") if kind not in facts.get("types", [])]
    if lacks:
        faults.append(f"board: it has no card type named {' or '.join(lacks)}")
    if separate and board_file(root):
        got["work_items"] = "none" if why else "project"
        if why:
            faults.append(f"board: no work item goes in this project's own backlog, as {why}")
        elif PLAIN.fullmatch(name):
            got["story_ref"] = f"{name}:"
        else:
            faults.append(f"board: its name, {name[:40]!r}, cannot name a story: use only letters, digits, dots and dashes")
    if separate:
        got["project_from_board"] = project_from_board(board, facts.get("projects", []), main)
    rest = os.path.relpath(os.path.realpath(root), main)
    got["path_from_board"] = (str(root) if rest.startswith("..") else
                              os.path.normpath(os.path.join(got["project_from_board"], rest)))
    if SHELL.search(got["path_from_board"] + got["project_from_board"]):
        faults.append("board: this project's path holds a character that a shell can read as code")
        got.update(path_from_board="", project_from_board="")
    return got


def chosen(root, environ, faults):
    """(the values, where each came from, the rules for done, whether setup has run), from the user's file and the project's."""
    values, source, rules, set_up = dict(DEFAULTS), {key: "default" for key in DEFAULTS}, DONE, False
    source["done"] = "default"
    for label, folder in (("yours", user_folder(environ)), ("project", root / ".reader-first")):
        path = folder / NAME
        text = read_file(path, faults)
        for key, value in settings_in(text, path, faults).items():
            why = refused(key, value, root, label == "project")
            if why:
                faults.append(f"{path}: {key}: {why}")
            else:
                values[key], source[key] = value, label
        own = rules_in(text, path, faults)
        if own:
            rules, source["done"] = own, label
        if label == "yours":
            set_up = any(source[key] == "yours" for key in source if key not in ("trusted", "checks-off"))
    return values, source, rules, set_up


def checks_off(cwd, environ):
    """(the names of the style checks that are off, "yours" or "project" or "default", each fault that can hide that setting)."""
    faults = []
    values, source, _, _ = chosen(project_root(cwd), environ, faults)
    other = re.compile(rf"ways-of-working\.md: (?:{'|'.join(key for key in DEFAULTS if key != 'checks-off')}|Definition of done): ")
    names = [] if values["checks-off"] == "none" else names_in(values["checks-off"])
    faults = [fault for fault in faults if not other.search(fault)]
    if len(faults) > MAX_FAULTS:
        faults[MAX_FAULTS:] = [f"and {len(faults) - MAX_FAULTS} more"]
    return names, source["checks-off"], faults


def read_settings(cwd, environ):
    root, faults, board_faults = project_root(cwd), [], []
    values, source, rules, set_up = chosen(root, environ, faults)
    if not values["papers"].startswith(("/", "~")) and any(links_out(root, root / values["papers"] / name) for name in PAPERS):
        faults.append(f"papers: {values['papers']} links to a place outside the project, or into .git, so it is not used")
        values["papers"] = ""
    main = main_checkout(root)
    got = dict(values, folder=str(root), project=str(main), board="none", separate=False, story_ref="", work_items="none",
               project_from_board="", path_from_board="", done=rules)
    if SHELL.search(f"{root}{main}"):
        faults.append("project: this project's path holds a character that a shell can read as code, so it is not given")
        got["project"] = ""
    elif no_main_folder(root):
        faults.append("project: this worktree has no main folder, as its repository is bare or is a submodule. Its trust and "
                      "its handoffs hold for this worktree alone, so copy each handoff out before the worktree is removed")
    home = home_folder(environ)
    why = distrust(root, main, values["trusted"], home, user_folder(environ) / NAME)
    board, config = find_board(values["board"], root, main, home, why, board_faults)
    if board:
        got.update(board_facts(board, config, root, main, values["waiting"], why, board_faults))
    if not board and source["done"] == "default":
        got["done"] = [NO_REGISTER.get(rule, rule) for rule in rules]
    faults = board_faults + faults      # the board's come first, so that a flood of bad lines cannot hide them
    if not got["project"]:              # the path is not printed anywhere, not even in a fault
        got["folder"] = "this folder"
        faults = [fault.replace(str(root), "this folder").replace(str(main), "this folder") for fault in faults]
    if len(faults) > MAX_FAULTS:
        faults[MAX_FAULTS:] = [f"and {len(faults) - MAX_FAULTS} more"]
    got.update(set_up=set_up, faults=faults, source=source)
    return got


def lines(got):
    source, items = got["source"], got["work_items"]
    out = [f"these values are for {got['folder']}. In another folder or worktree, run this again there",
           "setup: done" if got["set_up"] else SETUP_FIRST]
    out += [f"{key}: {got[key] or 'none'} ({source[key]})" for key in DEFAULTS if key != "trusted"]
    out.append(f"project: {got['project'] or 'none, see the fault'}")
    if got["board"] != "none":
        home = {"project": "in this project's own backlog", "none": "none, see the fault",
                "board": "on the board, which is separate" if got["separate"] else "on the board, in this project"}[items]
        story = f"{got['story_ref']}<story ID>" if got["story_ref"] else "its parent, with -p" if items == "board" else "none, see the fault"
        out += [f"work items: {home}", f"story reference: {story}", f"project from the board: {got['project_from_board'] or 'none'}",
                f"path from the board: {got['path_from_board'] or 'none'}"]
    out.append(f"definition of done ({source['done']}):")
    out += [f"- {rule}" for rule in got["done"]]
    if got["faults"]:
        out.append("faults: tell the user each one, before you rely on the value that it names")
    return out + [f"fault: {fault}" for fault in got["faults"]]


def main(argv, cwd=None, environ=None):
    got = read_settings(cwd or os.getcwd(), os.environ if environ is None else environ)
    if "--json" in argv:
        print(json.dumps(got, indent=2))
    else:
        for line in lines(got):
            print(shown(line))
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(errors="backslashreplace")      # a terminal that cannot show a letter must not stop the reader
    raise SystemExit(main(sys.argv[1:]))
