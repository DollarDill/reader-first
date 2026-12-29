"""List each shortcut comment in a repository, and check that it names a debt task that exists.

Usage: python3 shortcuts.py <repository> [--project <folder of the repository's Backlog.md project> | --no-board]

A shortcut comment follows Ponytail's form (c01848810e99), with the owner's debt task added:
    shortcut: <the limit>, <when to upgrade> (<debt task ID>)
The script reads the files that git tracks, and matches "shortcut:" only after a code comment marker, so a doc that
describes the form in backticks is not a shortcut. In a Python file only a real comment counts, not text in a
string. In a Markdown file only an HTML comment outside code counts. In any other language, a string that holds a comment marker
still reads as a comment. A comment that names no task ID is a fault. With --project, a named task that does not
exist, or is not labeled debt, is a fault too. With --no-board, a comment needs no task ID, only its limit. It skips figure files (.svg), eval fixtures under evals/files/, which
plant shortcuts on purpose, and saved eval results under eval-workspaces/. It prints each shortcut by file and line,
then each fault. It exits 1 on a fault, and 2 when git cannot read the folder.
"""
import io
import os
import re
import subprocess
import sys
import tokenize
from pathlib import Path

COMMENT = re.compile(r"(?:#|//|--|/\*|<!--|;)\s*shortcut:")
# An eval's input files plant shortcuts on purpose: evals/files/ anywhere, or evals/<name>/files/ at the top.
FIXTURE = re.compile(r"(^|/)(evals/files|eval-workspaces)/|^evals/([^/]+/){1,2}files/")
TASK = re.compile(r"\b[A-Z]{2,}-\d+(?:\.\d+)?\b")


def python_comments(path):
    """Each comment of a Python file by its line number, or None when the file does not parse."""
    try:
        tokens = tokenize.tokenize(io.BytesIO(path.read_bytes()).readline)
        return {t.start[0]: t.string for t in tokens if t.type == tokenize.COMMENT}
    except (OSError, SyntaxError, ValueError, tokenize.TokenError):
        return None


def markdown_comments(path):
    """Each line of a Markdown file's HTML comments by its number, apart from code."""
    try:
        text = path.read_text(errors="replace")
    except OSError:
        return None
    blank = lambda m: re.sub(r"[^\n]", " ", m.group(0))
    text = re.sub(r"(?ms)^ *(```|~~~).*?(?:^ *\1|\Z)", blank, text)
    text = re.sub(r"(`+)(?!`)[^\n]*?(?<!`)\1(?!`)", blank, text)
    lines = {}
    for m in re.finditer(r"(?s)<!--.*?(?:-->|\Z)", text):
        first = text.count("\n", 0, m.start()) + 1
        for n, line in enumerate(m.group(0).split("\n")):
            # Each line of the comment gets the marker, as the text can start on a line of its own.
            lines[first + n] = lines.get(first + n, "") + (line if n == 0 else "<!-- " + line.strip())
    return lines


READERS = {".py": python_comments, ".md": markdown_comments}


def shortcuts(repo):
    out = subprocess.run(["git", "-c", "core.quotePath=false", "grep", "-z", "-n", "-I", "-E", "shortcut:"], cwd=repo,
                         capture_output=True)
    if out.returncode > 1:  # 1 is "no match"
        raise OSError(out.stderr.decode(errors="replace").strip())
    found, comments = [], {}
    for line in out.stdout.decode(errors="replace").split("\n"):
        if not line:
            continue
        path, num, body = line.split("\0", 2)
        if path.endswith(".svg") or FIXTURE.search(path):
            continue
        read = READERS.get(Path(path).suffix)
        if read:
            if path not in comments:
                comments[path] = read(Path(repo) / path)
            if comments[path] is not None:
                body = comments[path].get(int(num), "")
        if COMMENT.search(body):
            limit = body.split("shortcut:", 1)[1]
            ids = [task for group in re.findall(r"\(([^()]*)\)", limit) for task in TASK.findall(group)]
            found.append((f"{path}:{num}", ids[-1] if ids else None, bool(re.search(r"\w", limit))))
    return found


def task_fault(project, task):
    env = dict(os.environ, BACKLOG_CWD=project)
    out = subprocess.run(["backlog", "task", "view", task, "--plain"], cwd=project, env=env, capture_output=True,
                         text=True)
    view = out.stdout + out.stderr
    if out.returncode or "not found" in view.lower() or f"# {task} " not in view:
        return "does not exist in the project"
    labels = re.search(r"^Labels: (.*)$", view, re.M)
    if not labels or "debt" not in [l.strip() for l in labels.group(1).split(",")]:
        return "is not labeled debt"
    return None


def main(argv):
    if not argv or argv[0].startswith("-"):
        print(__doc__.split("\n\n")[1])
        return 2
    repo, project, no_board = argv[0], None, "--no-board" in argv
    if "--project" in argv:
        project = argv[argv.index("--project") + 1]
    faults = []
    try:
        found = shortcuts(repo)
    except OSError as e:
        print(f"cannot read {repo}: {e}")
        return 2
    for where, task, limit in found:
        print(f"{where}  {task or '(no task)'}")
        if no_board:
            if not limit:
                faults.append(f"{where}: the shortcut names no limit")
        elif not task:
            faults.append(f"{where}: the shortcut names no debt task. Add its task ID: (<debt task ID>)")
        elif project:
            try:
                why = task_fault(project, task)
            except OSError as e:
                print(f"cannot ask the board about {task}: {e}. Install Backlog.md, or use --no-board")
                return 2
            if why:
                faults.append(f"{where}: {task} {why}")
    if faults:
        print(f"{len(faults)} faults:")
        for f in faults:
            print(f"  {f}")
        return 1
    print(f"{len(found)} shortcut(s), each naming its {'limit' if no_board else 'debt task'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
