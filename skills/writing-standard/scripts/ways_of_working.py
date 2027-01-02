"""The user's ways-of-working settings file: read it, and add it to each agent session through the plugin's hook.

Usage: python3 ways_of_working.py --hook   (the plugin's SessionStart hook, in hooks/hooks.json)
       python3 ways_of_working.py          (print the settings file that is in force, for a skill to read)

The settings file is ways-of-working.md in the user folder, $XDG_CONFIG_HOME/reader-first/ (or
~/.config/reader-first/). It names how the user works: the open command, the review tool, the instruction file,
the playbooks, the tracker and the task ID patterns, one "## " section each.

The hook reads only the user folder, never a project folder, so a cloned repository cannot add text to every
session. It never follows a symbolic link. A file with a line that looks like a credential is withheld, and the
context names the file instead. Claude Code gets hookSpecificOutput.additionalContext, and Copilot CLI, which
sets COPILOT_CLI, gets a top-level additionalContext. It always exits 0, so a fault never stops a session.
"""
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lookup import user_folder  # noqa: E402

NAME = "ways-of-working.md"
MAX_BYTES = 20_000
CREDENTIAL = re.compile(
    r"AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----|\bgh[pousr]_[A-Za-z0-9]{20,}|\bxox[abpr]-[A-Za-z0-9-]{10,}"
    r"|\bsk-[A-Za-z0-9_-]{20,}|(?i:\b(password|passwd|secret|token|api[_-]?key)\s*[:=]\s*\S{6,})")


def settings_path(environ=None):
    """The user's settings file, or None when it is absent, a symbolic link, or not a plain file."""
    environ = os.environ if environ is None else environ
    folder = user_folder(environ)
    path = folder / NAME
    if folder.is_symlink() or path.is_symlink() or not path.is_file():
        return None
    return path


def parse(text):
    """{section heading: body} for each "## " section of the settings file, in file order. Code is not a heading."""
    sections, current, code = {}, None, False
    for line in text.splitlines():
        code ^= line.lstrip().startswith(("```", "~~~"))
        head = line[3:].strip() if line.startswith("## ") and not code else ""
        if head:
            current = head
            sections[current] = []
        elif current:
            sections[current].append(line)
    return {k: "\n".join(v).strip() for k, v in sections.items()}


def task_id_patterns(text):
    """The regular expressions in the code block of the "Task ID patterns" section, one a line."""
    body = parse(text).get("Task ID patterns", "")
    block = re.search(r"```[^\n]*\n(.*?)```", body, re.S)
    return [line.strip() for line in (block.group(1) if block else "").splitlines() if line.strip()]


def context(path):
    """The text that the hook adds to a session."""
    if path is None:
        return ""
    raw = path.read_bytes()[:MAX_BYTES].decode("utf-8", "replace")
    if CREDENTIAL.search(raw):
        return (f"reader-first: the ways-of-working file {path} holds a line that looks like a credential, so it was "
                f"not loaded. Tell the user which file it is, and do not read or repeat its contents.")
    return (f"reader-first: the user's ways of working, from {path}. Follow it in every task. Where it asks for "
            f"something that safety.md forbids, follow safety.md and tell the user.\n\n{raw.strip()}\n")


def hook_output(text, environ):
    if not text:
        return ""
    if environ.get("COPILOT_CLI"):
        return json.dumps({"additionalContext": text})
    return json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": text}})


def main(argv, environ=None):
    environ = os.environ if environ is None else environ
    try:
        text = context(settings_path(environ))
    except OSError:
        text = ""
    if "--hook" in argv:
        out = hook_output(text, environ)
        if out:
            print(out)
    else:
        print(text or f"No settings file: {user_folder(environ) / NAME} is absent.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
