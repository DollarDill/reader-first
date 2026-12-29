#!/usr/bin/env python3
"""The scope log check: every idea took one exit of the owner's gate, and only the owner's trade added work.

Usage: python3 scope_log.py <the epic's doc>

The scope log is a table with the header "| Date | Idea | Exit | Why |", one row for each idea. Its exits:

- No
- Later: <the step that it waits for>
- Swap: <what> comes out. Your yes: <YYYY-MM-DD>
- Re-plan: <the date or the cost> moves <from what, to what>. Your yes: <YYYY-MM-DD>
- Waits on you: <the trade>, while the owner has not answered

The check fails closed: a row that it cannot read is a fault. It prints how many ideas took each exit, for the owner to
read at the step's gate, and prints them beside any faults too.

Exits 0 when the log passes, 1 with each fault on its own line, and 2 when the doc cannot be read.
"""
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "writing-standard" / "scripts"))
from log_table import read_log  # noqa: E402

COLUMNS = ["Date", "Idea", "Exit", "Why"]
EXITS = ("No", "Later", "Swap", "Re-plan", "Waits on you")
EXIT = re.compile(r"No|(Later|Swap|Re-plan|Waits on you): \S.*")
TRADE = re.compile(r"(Swap|Re-plan): (.*?)[. ]*(?:(?<=\. )|(?<=: ))Your yes: (\d{4}-\d{2}-\d{2})")
COMES_OUT = re.compile(r"(?!nothing\b|none\b|no \w+ comes?\b)\S.* comes? out", re.I)
MOVES = re.compile(r"\b(date|cost)\b.*\bmoves?\b", re.I)


def is_date(value):
    try:
        return bool(date.fromisoformat(value))
    except ValueError:
        return False


def check_row(row):
    if len(row) != len(COLUMNS):
        return [f"{len(row)} cells, not {len(COLUMNS)}"]
    when, idea, leaves, why = row
    faults = [f"no {name}" for name, there in (("date", re.search(r"\d", when)), ("idea", idea), ("why", why)) if not there]
    if any(re.search(r"<[^>]+>", cell) for cell in row):
        faults.append("a placeholder is left in it")
    if not EXIT.fullmatch(leaves):
        return faults + ["exit is No, or Later, Swap, Re-plan or Waits on you, each with a colon and its detail"]
    if not leaves.startswith(("Swap:", "Re-plan:")):
        return faults
    trade = TRADE.fullmatch(leaves)
    detail = trade[2] if trade else leaves.split(":", 1)[1].strip()
    if leaves.startswith("Swap:") and not COMES_OUT.match(detail):
        faults.append("names nothing that comes out for the idea")
    if leaves.startswith("Re-plan:") and not MOVES.search(detail):
        faults.append("names no date or cost that moves")
    if not (trade and is_date(trade[3])):
        faults.append('no yes from the owner: end the exit with "Your yes: <YYYY-MM-DD>". Only the owner adds work')
    return faults


def main(args):
    if len(args) != 1:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        text = Path(args[0]).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        print(f"cannot read the doc: {error}", file=sys.stderr)
        return 2
    rows, found, faults = read_log(text, COLUMNS, ("idea", "exit"))
    if not found and not faults:
        faults.append(f"no scope log: add a table with the header | {' | '.join(COLUMNS)} |")
    faults += [f"row {n}: {fault}" for n, row in enumerate(rows, 1) for fault in check_row(row)]
    for fault in faults:
        print(fault)
    if found:
        taken = [row[2].split(":")[0] if len(row) == len(COLUMNS) else "" for row in rows]
        counts = ", ".join(f"{taken.count(e)} {'waiting' if e == 'Waits on you' else e}" for e in EXITS)
        print(f"{len(rows)} idea{'' if len(rows) == 1 else 's'}: {counts}")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
