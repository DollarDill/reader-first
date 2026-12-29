"""Find the active reader-first custom files, for the lookup in references/lookup.md.

Usage: python3 lookup.py

It lists the project folder, .reader-first/ at the root of the git repository (or of the working folder when
there is no repository), and the user folder, $XDG_CONFIG_HOME/reader-first/ (or ~/.config/reader-first/). For
each custom file it prints the active one: the project file, then the user file; with neither, the built-in
file stays in force. ways-of-working.md adds text and replaces nothing, so both folders' files apply. Any other file is printed as ignored. A symbolic link is never followed and never active,
so a planted link cannot point the agent at a file outside the folders. A name that holds a character that does
not print, such as a newline, is never active and is printed escaped, so a file name in a cloned repository
cannot forge a line of this output. A folder whose own path holds such a character is not read. It reads
nothing but these two folders, and it always exits 0.
"""
import os
import re
import subprocess
from pathlib import Path

# The custom files of sub-project 3a, as paths relative to a folder. safety.md is never one of them.
CUSTOM = re.compile(r"^(sources\.md|publish\.md|ways-of-working\.md|templates/[^/]+\.md)$")


def shown(text):
    """The text as one printable line: a name that holds a newline or another character that does not print
    is escaped, so that it cannot start a line of its own."""
    return text if text.isprintable() else text.encode("unicode_escape").decode("ascii")


def project_root(cwd):
    try:
        done = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=cwd, capture_output=True,
                              encoding="utf-8", errors="surrogateescape")
    except OSError:
        return Path(cwd)
    return Path(done.stdout.strip()) if done.returncode == 0 and done.stdout.strip() else Path(cwd)


def home_folder(environ):
    """The user's home as a full path. A relative or empty HOME would name a folder of the project that the agent works
    in, so the account's own home takes its place."""
    home = environ.get("HOME", "")
    if os.path.isabs(home):
        return home
    try:
        import pwd
        home = pwd.getpwuid(os.getuid()).pw_dir
    except (ImportError, KeyError):
        home = os.path.expanduser("~") if os.name == "nt" else ""
    return home if os.path.isabs(home) else os.devnull      # a place that holds no file


def user_folder(environ):
    base = environ.get("XDG_CONFIG_HOME", "")
    return Path(base if os.path.isabs(base) else os.path.join(home_folder(environ), ".config")) / "reader-first"


def entries(folder):
    """(relative path, absolute path, is a link) for every file and link under folder, without following links."""
    found = []
    if folder.is_symlink() or not folder.is_dir():
        return found
    for dirpath, dirnames, filenames in os.walk(folder):
        base = Path(dirpath)
        for name in sorted(dirnames):
            if (base / name).is_symlink():
                found.append(((base / name).relative_to(folder).as_posix(), base / name, True))
        for name in sorted(filenames):
            path = base / name
            found.append((path.relative_to(folder).as_posix(), path, path.is_symlink()))
        dirnames[:] = sorted(d for d in dirnames if not (base / d).is_symlink())
    return found


def describe(folder, items):
    if folder.is_symlink():
        return f"{folder} (symbolic link, not read)"
    if not folder.is_dir():
        return f"{folder} (absent)"
    files = sum(1 for _, _, link in items if not link)
    return f"{folder} ({files} file{'' if files == 1 else 's'})"


def main(cwd=None, environ=None):
    cwd = cwd or os.getcwd()
    environ = os.environ if environ is None else environ
    folders = [("project", project_root(cwd) / ".reader-first"), ("user", user_folder(environ))]
    active, ignored = {}, []
    for label, folder in folders:
        if not str(folder).isprintable():  # the path itself would break a line of this output
            print(f"{label} folder: {shown(str(folder))} (a character in the path does not print, not read)")
            continue
        items = entries(folder)
        print(f"{label} folder: {shown(describe(folder, items))}")
        for rel, path, link in items:
            if link:
                ignored.append(f"ignored: {shown(rel)} = {shown(str(path))} (symbolic link)")
            elif not rel.isprintable():
                ignored.append(f"ignored: {shown(rel)} = {shown(str(path))} (a character in the name does not print)")
            elif not CUSTOM.fullmatch(rel):
                ignored.append(f"ignored: {shown(rel)} = {shown(str(path))} (not a custom file)")
            elif rel not in active:  # the project folder comes first, so its file wins
                active[rel] = f"active: {shown(rel)} = {shown(str(path))} ({label})"
            elif rel == "ways-of-working.md":  # both apply: the project's wins only where the two disagree
                active[rel] += f"\nalso active: {shown(rel)} = {shown(str(path))} ({label})"
    for rel in sorted(active):
        print(active[rel])
    if not active:
        print("active: none (use the built-in files)")
    for line in ignored:
        print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
