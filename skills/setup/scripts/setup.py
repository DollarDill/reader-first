"""Write a user's settings for the work skills, and make the board of this project ready for them.

Usage: python3 setup.py --board <"." | none | a folder> [--merge local|pull-request] [--open <command>] [--papers <folder>]
                        [--write]

Without --write it prints each file that it would change, and changes nothing. The setup skill runs it with --write only
after the user's yes. It writes the "## Settings" section of the user's own ways-of-working.md, and keeps every other
line of that file, and each setting that this run does not name. An empty answer removes a setting. With --board "." it
makes a Backlog.md board in this project when there is none, then adds what the skills need and the board lacks: the
types epic and story, and the column that waits on the user. It only adds words to the board's configuration. Then
Backlog.md itself reads the result, and when that is not what was meant, the old file comes back. A separate board is
named, and never changed. It commits nothing.

It exits 1, with the reason, when an answer does not fit or a file has a form that it cannot change safely. settings.py, beside the writing-standard skill,
reads the result.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "writing-standard" / "scripts"))
from lookup import home_folder, project_root, shown, user_folder  # noqa: E402
from settings import (CREDENTIAL, DEFAULTS, MAX_BYTES, MERGES, NAME, SHELL, board_config, board_file, full, lines,  # noqa: E402
                      links_out, main_checkout, read_file, read_settings, refused, settings_in)

INSTALL = "Backlog.md is not installed. Install it with: npm install -g backlog.md"


class Refused(Exception):
    pass


def answers(args, root, home):
    """The settings that this run names, each tested."""
    named = {key: value.strip() for key, value in vars(args).items() if key in DEFAULTS and value is not None}
    for key, value in named.items():
        if not value.isprintable() or "```" in value:
            raise Refused(f"{key}: the answer must be one line")
    if named.get("merge", "local") not in MERGES:
        raise Refused(f"merge: use {' or '.join(MERGES)}")
    why = refused("papers", named.get("papers", DEFAULTS["papers"]), root, True)
    if why:
        raise Refused(f"papers: {why}")
    if os.path.normpath(named["board"]) == ".":
        named["board"] = "."
    if named["board"] not in (".", "none"):
        board = os.path.normpath(root / full(named["board"], home))
        if not board_file(Path(board)):
            raise Refused(f"board: no Backlog.md board is at {named['board']}")
        named["board"] = short(board, home)
    return named


def short(path, home):
    return "~" + path[len(home):] if path.startswith(home + os.sep) else path


def with_trust(trusted, main, home):
    """The trusted list with this project on it once."""
    items = [item.strip() for item in trusted.split(",") if item.strip()]
    if str(main) not in [os.path.realpath(full(item, home)) for item in items]:
        if "," in str(main):
            raise Refused("board: this project's path holds a comma, so it cannot go on the trusted list")
        items.append(short(str(main), home))
    return ", ".join(items)


def user_text(path):
    """The whole of the user's file, or a refusal: a part of it must never be written back as the whole."""
    if not path.is_file():
        return ""
    raw = path.read_bytes()
    if len(raw) > MAX_BYTES:
        raise Refused(f"{path} is over {MAX_BYTES} bytes, which is more than the skills read. Make it shorter first")
    return raw.decode("utf-8")


def new_text(old, changes):
    """The user's file with these settings changed in its Settings code block, and every other line as it was."""
    end = "\r\n" if "\r\n" in old else "\n"
    rows, code, start, fence = old.splitlines(keepends=True), False, None, []
    for i, row in enumerate(rows):
        if row.lstrip().startswith(("```", "~~~")):
            code = not code
            if start is not None and len(fence) < 2:
                fence.append(i)
        elif row.startswith("## ") and not code:
            if start is not None:
                break
            start = i if row[3:].strip() == "Settings" else None
    todo = {key: changes[key] for key in DEFAULTS if key in changes}
    if len(fence) < 2:
        block = ["```text" + end] + [f"{key}: {value}{end}" for key, value in todo.items() if value] + ["```" + end]
        if start is not None:
            return "".join(rows[:start + 1] + [end] + block + rows[start + 1:])
        head = old if not old or old.endswith("\n") else old + end
        return (head + end if head else f"# Ways of working{end}{end}") + "".join([f"## Settings{end}{end}"] + block)
    inside = []
    for row in rows[fence[0] + 1:fence[1]]:
        key = row.partition(":")[0].strip()
        if key not in todo:
            inside.append(row)
        elif todo[key]:
            inside.append(f"{key}: {todo.pop(key)}{end}")
    present = {row.partition(":")[0].strip() for row in inside}
    inside += [f"{key}: {value}{end}" for key, value in todo.items() if value and key not in present]
    return "".join(rows[:fence[0] + 1] + inside + rows[fence[1]:])


def refuse_unreadable(text, want, path):
    """Refuse a file that the reader would not read back as the user's answers."""
    if len(text.encode("utf-8")) > MAX_BYTES:
        raise Refused(f"{path} would be over {MAX_BYTES} bytes, which is more than the skills read. Make it shorter first")
    if CREDENTIAL.search(text):
        raise Refused("an answer looks like a credential, and the skills never read a file that holds one")
    if settings_in(text, path, []) != want:
        raise Refused(f"{path} has a form that this script does not change safely. Keep one Settings section, with one code "
                      "block between lines of three backticks, and each setting in it once. Then run this again")


def add_to_list(text, key, items, last, whole):
    """The configuration with these items added to a list, before its last item or before its first, or None when the
    list has a form that this does not change. whole is the list to write when the board names none."""
    text += "" if text.endswith("\n") else "\n"
    words = [json.dumps(item, ensure_ascii=False) for item in items]
    found = re.search(rf"(?m)^{key}:[ \t]*\[([^\[\]\n]*)\][ \t]*(?:#[^\n]*)?\r?$", text)
    if found:
        body = found.group(1)
        commas = [m.start() for m in re.finditer(r""""(?:\\.|[^"\\])*"|'(?:''|[^'])*'|,""", body) if m.group() == ","]
        at = commas[-1] + 1 if last and commas else 0
        body = body[:at] + (" " if at else "") + ", ".join(words) + (", " if body[at:].strip() else "") + body[at:].lstrip()
        return text[:found.start(1)] + body + text[found.end(1):]
    found = re.search(rf"(?m)^{key}:[ \t]*(?:#[^\n]*)?\r?\n((?:[ \t]*(?:- [^\n]*|#[^\n]*)?\r?\n)+)", text)
    rows = list(re.finditer(r"(?m)^([ \t]*)- [^\n]*?(\r?\n)", found.group(1))) if found else []
    if rows:
        row = rows[-1 if last else 0]
        at = found.start(1) + row.start()
        return text[:at] + "".join(f"{row.group(1)}- {word}{row.group(2)}" for word in words) + text[at:]
    if not re.search(rf"(?m)^[^\w\n]*{key}\b", text):
        return text + f"{key}: {json.dumps(whole, ensure_ascii=False)}\n"
    return None


def ask_backlog(root, *args):
    done = subprocess.run(["backlog", *args], cwd=root, env=dict(os.environ, BACKLOG_CWD=str(root)), capture_output=True,
                          text=True)
    if done.returncode:
        raise Refused(f"board: backlog {args[0]} failed: {(done.stderr or done.stdout).strip()[:300]}")
    return done.stdout.strip()


def make_board(root, waiting):
    if not board_file(root):
        ask_backlog(root, "init", root.name, "--defaults", "--no-agent-instructions")
    config = board_file(root)
    if not config:
        raise Refused("board: backlog init made no configuration file")
    columns, types = (ask_backlog(root, "config", "get", key) for key in ("statuses", "types"))
    old = config.read_bytes()
    text, want_columns, want_types = old.decode("utf-8"), columns, types
    lacks = [kind for kind in ("epic", "story") if f", {kind}, " not in f", {types}, "]
    if f", {waiting}, " not in f", {columns}, ":
        last = (board_config(config).get("statuses") or [""])[-1]
        text = add_to_list(text, "statuses", [waiting], True, []) if last and columns.endswith(last) else None
        want_columns = f"{columns[:len(columns) - len(last)]}{waiting}, {last}"
    if lacks and text is not None:
        text, want_types = add_to_list(text, "types", lacks, False, lacks + types.split(", ")), ", ".join(lacks + [types])
    by_hand = (f"board: {config} has a form that this script does not change safely. Add the column {waiting!r} before the "
               f"last one in statuses, and {' and '.join(lacks) or 'nothing'} to types, then run this again")
    if text is None:
        raise Refused(by_hand)
    if text == old.decode("utf-8"):
        return
    replace(config, text)
    try:
        now = [ask_backlog(root, "config", "get", key) for key in ("statuses", "types")]
        ask_backlog(root, "task", "list", "--plain", "--max-count", "1")
        right = now == [want_columns, want_types]
    except Refused:
        right = False
    if not right:
        config.write_bytes(old)
        raise Refused(by_hand)


def replace(path, text):
    """Write a file in one step, so that a fault leaves the old one whole."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=path.parent)
    with os.fdopen(fd, "w", encoding="utf-8", newline="") as file:
        file.write(text)
    if path.exists():
        shutil.copymode(path, tmp)
    os.replace(tmp, path)


def main(argv, environ=None):
    environ = os.environ if environ is None else environ
    parser = argparse.ArgumentParser(description="Write the settings of the work skills.")
    parser.add_argument("--board", required=True)
    for name in ("--merge", "--open", "--papers"):
        parser.add_argument(name)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)
    root, home = project_root(os.getcwd()), home_folder(environ)
    path, faults = user_folder(environ) / NAME, []
    try:
        named = answers(args, root, home)
        has = settings_in(read_file(path, faults), path, [])
        if faults:
            raise Refused(faults[0])
        old = user_text(path)
        own = named["board"] == "."
        if named["board"] != "none" and (own or board_file(root)) and SHELL.search(f"{root}{main_checkout(root)}"):
            raise Refused("board: this project's path holds a character that a shell can read as code. Rename the folder first")
        if own and not board_file(root) and not shutil.which("backlog"):
            raise Refused(INSTALL)
        for folder in ("backlog", ".backlog") if own else ():
            if os.path.lexists(root / folder) and links_out(root, root / folder):
                raise Refused(f"board: {folder} is a link to a place outside the project")
        if own and board_file(root) and os.path.islink(board_file(root)):
            raise Refused(f"board: {board_file(root)} is a link, so this script does not change it")
        if own or (named["board"] != "none" and board_file(root)):
            named["trusted"] = with_trust(has.get("trusted", ""), main_checkout(root), home)
        text, waiting = new_text(old, named), has.get("waiting", DEFAULTS["waiting"])
        refuse_unreadable(text, {key: value for key, value in {**has, **named}.items() if value}, path)
        if not args.write:
            print(f"{path} would hold:\n\n{text}")
            if own:
                print(f"The board in {root}, {'which exists' if board_file(root) else 'which is new'}, would get what it lacks of:\n"
                      f"the column {waiting}, before the last one, and the card types epic and story\n")
            print("nothing is written yet")
            return 0
        if own:
            make_board(root, waiting)
        replace(path, text)
    except (Refused, OSError, UnicodeDecodeError) as why:
        print(shown(f"nothing in {path} is changed. {why}"))
        return 1
    print(f"written: {path}")
    for line in lines(read_settings(str(root), environ)):
        print(shown(line))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
