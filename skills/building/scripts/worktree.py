"""Reuse the open worktree, or make one with plain git, as Ponytail's task-to-pr skill does (c01848810e99).

Usage: python3 worktree.py <branch>

From a linked worktree, it prints that worktree's path and changes nothing. From a main checkout, it makes
.worktrees/<branch> on a new branch from the default branch, adds .worktrees/ to .git/info/exclude when git does not
already ignore it, and prints the path. A worktree that already exists for that path is reused. The last line of
its output is the path.
"""
import subprocess
import sys
from pathlib import Path


def git(*args, cwd=None, check=True):
    out = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    if check and out.returncode:
        raise SystemExit(f"git {' '.join(args)} failed: {out.stderr.strip()}")
    return out


def default_branch(top):
    head = git("symbolic-ref", "--short", "refs/remotes/origin/HEAD", cwd=top, check=False).stdout.strip()
    if head:
        # A merge waits for the owner's push, so the local branch can hold work that the remote does not have yet.
        # Use the remote only when it holds all of the local branch, or when there is no local branch.
        local = head.partition("/")[2]
        if git("rev-parse", "--verify", "--quiet", f"refs/heads/{local}", cwd=top, check=False).returncode:
            return head
        behind, ahead = (git("merge-base", "--is-ancestor", *pair, cwd=top, check=False).returncode == 0
                         for pair in ((local, head), (head, local)))
        if not behind and not ahead:
            print(f"{local} and {head} both have commits that the other lacks. This starts from {local}")
        return head if behind else local
    for name in ("main", "master"):
        if git("rev-parse", "--verify", "--quiet", name, cwd=top, check=False).returncode == 0:
            return name
    return "HEAD"


def main(argv):
    if len(argv) != 1:
        print(__doc__.split("\n\n")[1])
        return 2
    branch = argv[0]
    dirs = git("rev-parse", "--path-format=absolute", "--git-dir", "--git-common-dir").stdout.split()
    top = Path(git("rev-parse", "--show-toplevel").stdout.strip())
    if len(dirs) == 2 and Path(dirs[0]) != Path(dirs[1]):
        print(f"reusing the linked worktree at {top}")
        print(top)
        return 0
    dest = (top / ".worktrees" / branch).resolve()
    listed = git("worktree", "list", "--porcelain", cwd=top).stdout
    if f"worktree {dest}\n" in listed + "\n":
        print(f"reusing the worktree at {dest}")
        print(dest)
        return 0
    if git("check-ignore", "-q", f".worktrees/{branch}", cwd=top, check=False).returncode != 0:
        exclude = Path(dirs[1]) / "info" / "exclude"
        exclude.parent.mkdir(parents=True, exist_ok=True)
        with exclude.open("a") as f:
            f.write("\n.worktrees/\n")
    exists = git("rev-parse", "--verify", "--quiet", f"refs/heads/{branch}", cwd=top, check=False).returncode == 0
    if exists:
        git("worktree", "add", str(dest), branch, cwd=top)
    else:
        git("worktree", "add", "-b", branch, str(dest), default_branch(top), cwd=top)
    print(f"made the worktree at {dest}, on branch {branch}")
    print(dest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
