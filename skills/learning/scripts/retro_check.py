#!/usr/bin/env python3
"""The retro check: each learning goes to the owner or goes ahead alone, by the owner's written line.

Usage: python3 retro_check.py <doc with a learnings table> [--for-owner]

The learnings table has the header "| # | Learning | Evidence | Fix lands in | Who | Answer |".

A learning goes ahead without the owner ("Agent") only when every file that its fix lands in is a note in Claude
Code's memory folder, a work item in the repository's own Backlog.md project, a handoff, or a test. Every other place comes to the owner ("Owner"): a rule
file, a skill, a playbook, a template, the board's structure, or anything other sessions must follow. The check fails
closed, so a place that it does not know comes to the owner.

- Evidence holds a link, or a path:line or a command in backticks. "Fix lands in" names each file in backticks.
- An Owner row's answer: "Waits on you", "Apply", "Applied after your yes in `<commit>`" or "Skip: <reason>".
- An Agent row's answer: "To apply", "Applied in `<commit or file>`" or "Skip: <reason>".
- With --for-owner, the doc is one that the owner reads, so it holds no Agent row.
- A retro that found nothing says "No learnings." on a line of its own.

Exits 0 when the doc passes, 1 with each fault on its own line, and 2 when the doc cannot be read.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "writing-standard" / "scripts"))
from log_table import read_log, without_code_blocks  # noqa: E402

COLUMNS = ["#", "Learning", "Evidence", "Fix lands in", "Who", "Answer"]
CODE = re.compile(r"`([^`<>]+)`")
LINK = re.compile(r"\]\([^)<>]+\)")
PROOF = re.compile(r"`[^`<>]*(:\d|\S \S)[^`<>]*`|`[0-9a-f]{7,40}`")
ALONE = (re.compile(r"^(~|/Users/[^/]+|/home/[^/]+)/\.claude/projects/[^/]+/memory/[^/]+\.md$"),
         re.compile(r"^backlog/tasks/[^/]+\.md$"),
         re.compile(r"^(?![/~])(.+/)?handoff/\d{4}-\d\d-\d\d-\d{6}-[^/]+\.md$"),
         re.compile(r"^tests/.+|^(?![/~])(.+/)?test_[^/]+\.py$"))
SKIP = r"Skip: [^<\s].*"
ANSWERS = {"Owner": re.compile(rf"Waits on you|Apply|Applied after your yes in `[^`<>]+`|{SKIP}"),
           "Agent": re.compile(rf"To apply|Applied in `[^`<>]+`|{SKIP}")}


def goes_ahead_alone(path):
    return ".." not in Path(path).parts and any(p.match(path) for p in ALONE)


def check_row(row, for_owner):
    if len(row) != len(COLUMNS):
        return [f"{len(row)} cells, not {len(COLUMNS)}"]
    _, learning, evidence, lands, who, answer = row
    faults = [] if learning else ["no learning"]
    if not (PROOF.search(evidence) or LINK.search(evidence)):
        faults.append("no evidence: give a link, or a path:line or a command in backticks")
    paths = CODE.findall(lands)
    if not paths:
        faults.append("names no file in backticks that its fix lands in")
    elif re.sub(r"\band\b|[\s,;]", "", CODE.sub("", lands)):
        faults.append("a place outside backticks: name each file in backticks, and nothing else")
    if who not in ANSWERS:
        return faults + ["who is Owner or Agent"]
    alone = bool(paths) and all(map(goes_ahead_alone, paths))
    if paths and who == "Agent" and not alone:
        faults.append("comes to the owner: its fix lands outside a memory note, a work item or a test")
    if who == "Owner" and alone:
        faults.append("goes ahead without the owner: its fix lands only in a memory note, a work item or a test")
    if who == "Agent" and for_owner:
        faults.append("stays out of the owner's doc: it goes ahead without the owner")
    if not ANSWERS[who].fullmatch(answer):
        faults.append(f"answer does not fit a row for the {who.lower()}")
    return faults


def main(args):
    docs = [a for a in args if a != "--for-owner"]
    if len(docs) != 1:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        text = Path(docs[0]).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        print(f"cannot read the doc: {error}", file=sys.stderr)
        return 2
    rows, _, faults = read_log(text, COLUMNS, ("learning", "fix lands"))
    none = re.search(r"^No learnings\.\s*$", without_code_blocks(text)[0], re.M)
    if none and rows:
        faults.append('it says both "No learnings." and lists a learning')
    if not (rows or none or faults):
        faults.append('no learnings table: list each learning, or write "No learnings." on its own line')
    faults += [f"row {n}: {fault}" for n, row in enumerate(rows, 1) for fault in check_row(row, "--for-owner" in args)]
    print("\n".join(faults) if faults else f"{len(rows)} learnings, each on its side of the line")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
