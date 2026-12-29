#!/usr/bin/env python3
"""List each doc that a branch's change touches, for the knowledge base item of the owner's definition of done.

Usage: python3 docs_touched.py <repository> --base <branch>

From beads-superpowers' docs audit: read the diff, find every doc that it touches, and catch the doc that no one
updated. The script lists the files that `git diff <base>...HEAD` changes, with a renamed file under its old path
and its new one. Then it lists each tracked Markdown file that names one of them, by its path from the repository
root or by a relative link that resolves to it: "updated" when the branch changed that doc too, "to check" when it
did not. Last, it lists each changed file that no doc names, for a look at whether a doc needs a line for it. Eval
fixtures, eval workspaces and local handoffs are skipped. The run then reads each doc on the list and updates each
one that is out of date. It uses plain git only, from any folder of the repository.

Exits 0 with the list, or 2 when git cannot read the repository or the base branch.
"""
import argparse
import posixpath
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

# An eval's input files, saved eval results, and handoffs, which are records of one day
SKIP = re.compile(r"(^|/)(evals/files|eval-workspaces)/|^evals/([^/]+/){1,2}files/"
                  r"|(^|/)handoff/\d{4}-\d\d-\d\d-\d{6}-[^/]+\.md$")
# A link target: <a path with spaces>, or a path, then an optional "title".
LINK = re.compile(r"\]\(\s*(?:<([^>]+)>|([^)\s]+))(?:\s+\"[^\"]*\")?\s*\)")
# A path counts as named only where it does not continue a longer path or name.
EDGE_BEFORE = r"(?<![\w./-])"
EDGE_AFTER = r"(?![\w/-])"


class GitError(Exception):
    pass


def git(repo, *args):
    out = subprocess.run(["git", "-c", "core.quotePath=false", *args], cwd=repo, capture_output=True, text=True)
    if out.returncode:
        raise GitError(f"git {' '.join(args)} failed: {out.stderr.strip()}")
    return out.stdout


def skipped(path):
    return bool(SKIP.search(path))


def named(doc, text, changed):
    """The changed paths that a doc names, by root path or by a relative link."""
    hits = {path for path in changed if re.search(EDGE_BEFORE + re.escape(path) + EDGE_AFTER, text)}
    folder = posixpath.dirname(doc)
    for angled, plain in LINK.findall(text):
        target = unquote((angled or plain).split("#", 1)[0])
        if not target or "://" in target or target.startswith("mailto:"):
            continue
        resolved = posixpath.normpath(posixpath.join(folder, target))
        if resolved in changed:
            hits.add(resolved)
    return hits - {doc}


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("repository")
    parser.add_argument("--base", required=True, help="the branch that the change merges into")
    args = parser.parse_args(argv[1:])
    if args.base.startswith("-"):
        print(f"the base branch cannot start with '-': {args.base}", file=sys.stderr)
        return 2
    try:
        repo = Path(git(Path(args.repository), "rev-parse", "--show-toplevel").strip())
        diff = git(repo, "diff", "--no-renames", "--name-only", f"{args.base}...HEAD", "--")
        listed = git(repo, "ls-files", "--", "*.md")
    except (GitError, OSError) as err:
        print(err, file=sys.stderr)
        return 2
    changed = sorted(p for p in diff.splitlines() if p)
    docs = sorted(p for p in listed.splitlines() if p and not skipped(p))
    print(f"Changed files against {args.base}: {len(changed)}")
    for path in changed:
        print(f"  {path}")
    touched, seen = [], set()
    for doc in docs:
        file = repo / doc
        hits = named(doc, file.read_text(errors="replace"), set(changed)) if file.exists() else set()
        if hits or doc in changed:
            touched.append((doc, "updated" if doc in changed else "to check", sorted(hits)))
            seen |= hits
    print(f"Docs that the change touches: {len(touched)}")
    for doc, state, hits in touched:
        names = f", names {', '.join(hits)}" if hits else ""
        print(f"  {doc}: {state}{names}")
    alone = [p for p in changed if p not in seen and not p.endswith(".md") and not skipped(p)]
    print(f"Changed files named by no doc: {len(alone)}")
    for path in alone:
        print(f"  {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
