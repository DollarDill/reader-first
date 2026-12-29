"""reader-first's session rules and route table: the plugin's hooks add them to each agent session and subagent.

Usage: python3 session_context.py              (the SessionStart hook, on start, resume, clear and compact)
       python3 session_context.py --subagent   (the SubagentStart hook)

The user's settings choose what a session gets. Before setup it gets nothing, as many customers only write documents,
and a skill loads by its own description. After setup it gets session-rules.md, or session-rules-no-board.md for a user
with no board, then the router skill's route-table.md. A subagent gets the same table, after a few lines that keep it to
its task, as Ponytail's subagent hook does with its rules. Each file is the plugin's own, and no text from a settings
file or a project folder is printed, so a cloned repository cannot add text to every session. The hooks run python3 -I,
so a module planted in the project folder never runs. Claude Code gets
hookSpecificOutput.additionalContext, and Copilot CLI, which sets COPILOT_CLI, gets a top-level additionalContext.
Claude Code cuts a hook's text at 10,000 characters, and a test holds both under it. It always exits 0, so a fault
never stops a session. Plan 3's settings hook, skills/writing-standard/scripts/ways_of_working.py, runs beside it.
"""
import json
import os
import sys
from pathlib import Path

HOOKS = Path(__file__).resolve().parent
RULES = HOOKS / "session-rules.md"
NO_BOARD = HOOKS / "session-rules-no-board.md"
READER = HOOKS.parent / "skills" / "writing-standard" / "scripts"
TABLE = HOOKS.parent / "skills" / "router" / "references" / "route-table.md"
MAX_BYTES = 20_000
SUBAGENT = """reader-first: you are a subagent.

- Do the task that you were given, and nothing beyond it. Its brief comes before the table below.
- Send a question or a new idea back to the session that started you, never to the owner.
- The session that started you runs `scope-gate`, `stress-test` and `handoff`. Leave them to it.
- Never move a card, merge or push, unless the brief says so."""
EVAL_RUNNER = "eval-runner"          # no eval may read the plugin's text, as its answers would be in it


def own_text(path):
    """The file's text, or "" when it is absent, a symbolic link, or unreadable."""
    try:
        if path.is_symlink() or not path.is_file():
            return ""
        return path.read_bytes()[:MAX_BYTES].decode("utf-8", "replace").strip()
    except OSError:
        return ""


def setup(environ):
    """(has the user run setup, does the user have a board), from the settings reader."""
    sys.path.insert(0, str(READER))
    try:
        from settings import read_settings
    except ImportError:              # a broken install: keep the limits of a subagent in place
        return True, True
    try:
        got = read_settings(os.getcwd(), environ)
    except Exception:                # a fault never stops a session, and never adds rules that may not fit
        return False, False
    # A board that cannot be used still gets the board rules: its fault must reach the user, not turn tracking off
    return got["set_up"], got["board"] != "none" or any(fault.startswith("board:") for fault in got["faults"])


def context(subagent, environ):
    done, board = setup(environ)
    if not done:
        return ""
    table = own_text(TABLE)
    if subagent:
        return f"{SUBAGENT}\n\n{table}".strip()
    return "\n\n".join(part for part in (own_text(RULES if board else NO_BOARD), table) if part)


def agent_type(raw):
    """The subagent's type from the event's JSON, or "" when the input is not such an event."""
    try:
        event = json.loads(raw)
    except ValueError:
        return ""
    return str(event.get("agent_type", "")) if isinstance(event, dict) else ""


def hook_output(text, environ, event="SessionStart"):
    if not text:
        return ""
    if environ.get("COPILOT_CLI"):
        return json.dumps({"additionalContext": text})
    return json.dumps({"hookSpecificOutput": {"hookEventName": event, "additionalContext": text}})


def main(args=(), environ=None):
    environ = os.environ if environ is None else environ
    try:
        raw = sys.stdin.read() if sys.stdin else ""
    except (OSError, ValueError):
        raw = ""
    subagent = "--subagent" in args
    if subagent and agent_type(raw).split(":")[-1] == EVAL_RUNNER:
        return 0
    out = hook_output(context(subagent, environ), environ, "SubagentStart" if subagent else "SessionStart")
    if out:
        print(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
