#!/usr/bin/env python3
"""The done gate: a merge doc proves each item of the owner's definition of done, and answers every review finding.

Usage: python3 done_gate.py <merge doc>

The rules for done come from the settings: the user's or the team's own list, or the seven that ship with the plugin
(skills/writing-standard/scripts/settings.py). The merge doc lists each rule by its own words, in the section named
"Definition of done" or "Ready to merge". Each must be ticked, with "Evidence:" that holds a link or a command in
backticks. A rule that ends in "(can wait)" may wait on the owner instead ("Waits on you:"), such as the customer's look.
A rule that this project cannot meet, such as a real environment for a library, stays unticked with "Does not apply:" and
its reason, in three words or more. The gate prints each one, so that the owner hears it before a yes. The acceptance
criteria always apply, and so does at least one rule.

The review rounds sit in the Appendix, one "### Round N" heading each, numbered 1, 2, 3 in order. The gate fails
closed: each bullet in a round must be a finding of that round, "- R<N>.<k> <Must fix|Should fix|Nice to have>: ",
with an answer, "Answer: Fixed in `<commit>`" or "Answer: Rejected: <reason>". A finding may wrap onto indented lines. A finding written as
plain prose, with no number and no group, is not seen.
The rounds end with a round of "No findings.", or at round 10 with "Stopped at round 10:" and what is left.

The doc opens with a figure of what changed, or a short diff for a small change, then the evidence, then the merge danger.

Exits 0 when the doc passes, 1 with each fault on its own line, and 2 when the doc cannot be read.
"""
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "writing-standard" / "scripts"))
from settings import read_settings  # noqa: E402

SKIPPED = "Does not apply:"
CAN_WAIT = re.compile(r"\s*\(can wait\)\.?$", re.I)
LIST = re.compile(r"^## (?:\d+ )?(?:Definition of done|Ready to merge)\s*$", re.M | re.I)
# What the merge doc templates hold before anyone fills them in
UNFILLED = ("<the command>", "<the failing test", "<the passing test", "<one-way or two-way>", "<What the evidence shows")
OPENING = ("## 1 What changed", "## 2 Evidence, before and after", "## 3 Merge danger")
MAX_ROUNDS = 10
FINDING = re.compile(r"^- R(\d+)\.(\d+) (Must fix|Should fix|Nice to have): \S")
ANSWER = re.compile(r"Answer: (Fixed in `[^`<>]+`|Rejected: [^<\s])")
# A link in angle brackets counts when it names a file or an address: `<path>` alone is a template's placeholder
PROOF = re.compile(r"\]\([^)<>]+\)|\]\(<[^<>\n]*[./#][^<>\n]*>\)|`[^`<>]+`")
STOPPED = re.compile(r"^Stopped at round 10: [^<\s]", re.M)


def section(text, heading):
    """The text under a "## " heading, up to the next "## " heading."""
    match = re.search(rf"^{re.escape(heading)}\b.*$", text, re.M)
    if not match:
        return ""
    rest = text[match.end():]
    end = re.search(r"^## ", rest, re.M)
    return rest[:end.start()] if end else rest


def unfilled(body):
    """A placeholder of the template that is still there, or None. A name in backticks or a link's target is not one."""
    left = next((mark for mark in UNFILLED if mark in body), None)
    prose = re.sub(r"```.*?```|`[^`\n]*`|\]\(<[^>\n]*>\)", "", body, flags=re.S)
    found = re.search(r"(?<!\w)<(?!(?:a|br|b|i|p|img|kbd|sub|sup|div|span|table|tr|td|th|hr|details|summary)\b)[A-Za-z][^<>=\n]* [^<>=\n]*>", prose)
    return left or (found.group(0)[:40] if found else None)


def check_opening(text):
    places = [text.find(f"\n{h}\n") for h in OPENING]
    faults = [f"missing section: {h}" for h, at in zip(OPENING, places) if at < 0]
    if not faults and places != sorted(places):
        faults.append("the opening is out of order: what changed, then the evidence, then the merge danger")
    changed = section(text, OPENING[0])
    if "### Figure 1:" not in changed and not re.search(r"```[^\n]*\n\s*[^\s`].*?```", changed, re.S):
        faults.append("no Figure 1 of what changed in section 1, and no short diff in its place")
    for heading in OPENING:
        body = section(text, heading)
        left = unfilled(body)
        if f"\n{heading}\n" in text and not re.search(r"(?m)^(?!>)[^\s]", body):
            faults.append(f"{heading[3:]}: holds nothing")
        if left:
            faults.append(f"{heading[3:]}: still holds the template's placeholder {left.rstrip('>')}>")
    return faults


def check_done(text, rules, skipped):
    """Each fault in the list for done. Each rule that does not apply goes into skipped, with its reason."""
    heading = LIST.search(text)
    if not heading:
        return ["definition of done: no list, under a heading named Definition of done or Ready to merge"]
    lines = [l for l in bullets(section(text, heading.group(0).strip())) if l.startswith("- [")]
    faults = {}
    for rule in sorted(rules, key=len, reverse=True):       # the longest first, so that each line proves one rule
        item, may_wait = CAN_WAIT.sub("", rule).rstrip("."), bool(CAN_WAIT.search(rule))
        line = next((l for l in lines if l[6:].startswith(item)), None)
        if line is None:
            faults[rule] = f"definition of done: missing item: {item}"
            continue
        lines.remove(line)
        ticked = line[:6].lower() == "- [x] "
        evidence = line.split("Evidence:", 1)[1] if "Evidence:" in line else ""
        waits = line.split("Waits on you:", 1)[1].strip() if "Waits on you:" in line else ""
        if ticked and SKIPPED in line:
            faults[rule] = f"definition of done: a rule that does not apply stays unticked: {item}"
            continue
        if ticked and PROOF.search(evidence):
            continue
        reason = line.split(SKIPPED, 1)[1].strip() if SKIPPED in line else ""
        if not ticked and len(reason.split()) >= 3 and not reason.startswith("<"):
            if not re.search(r"acceptance criteri(on|a)", item, re.I):
                skipped.append(f"{item}: {reason}")
                continue
            faults[rule] = f"definition of done: always applies: {item}"
            continue
        if not ticked and reason and not reason.startswith("<"):
            faults[rule] = f"definition of done: say why it does not apply in three words or more: {item}"
            continue
        if may_wait and not ticked and waits and not waits.startswith("<"):
            continue
        faults[rule] = (f"definition of done: not proven: {item}" if not ticked else
                        f"definition of done: ticked with no link or command as evidence: {item}")
    if rules and len(skipped) == len(rules):
        return ["definition of done: no rule is proven, as every one is said not to apply"]
    return [faults[rule] for rule in rules if rule in faults]


def bullets(body):
    """Each bullet of a round, with its indented continuation lines joined on."""
    items = []
    for line in body.splitlines():
        if line.startswith("- "):
            items.append(line.rstrip())
        elif items and line.startswith((" ", "\t")) and line.strip():
            items[-1] += " " + line.strip()
    return items


# A finding that bullets() cannot read: another list form, a table row, an indented bullet, or a line of its own
GROUP = r"(?:Must fix|Should fix|Nice to have)\b"
MISSED = re.compile(rf"[*+]\s|\||\d+[.)]\s|\W*(?:R\d+\.\d+\b|{GROUP})")
INDENTED = re.compile(rf"\s+(?:(?:[-*+]\s|\||\d+[.)]\s)\W*(?:R\d+\.\d+\b|{GROUP})|\W*R\d+\.\d+\W+{GROUP})")
ONE = re.compile(rf"\bR\d+\.\d+\W+{GROUP}")


def round_body(text):
    """A round ends at the next heading, unless a finding follows that heading: then the round goes on."""
    head, *rest = re.split(r"(?m)^#{1,3} ", text, maxsplit=1)
    return text if rest and ONE.search(rest[0]) else head


def check_rounds(text):
    appendix = section(text, "## Appendix")
    parts = re.split(r"^### Round (\d+)\s*$", appendix, flags=re.M)
    found = [(int(parts[i]), round_body(parts[i + 1])) for i in range(1, len(parts), 2)]
    if not found:
        return ["no review round in the Appendix: run the rounds until one finds nothing"]
    faults = []
    numbers = [n for n, _ in found]
    if numbers != list(range(1, len(found) + 1)):
        faults.append(f"the rounds run {', '.join(map(str, numbers))}: rounds run 1, 2, 3, in order")
    for number, body in found:
        for line in body.splitlines():
            if not line.startswith("- ") and (MISSED.match(line) if line[:1] not in " \t" else INDENTED.match(line)):
                faults.append(f"round {number}: not a finding in the form '- R{number}.<k> <Must fix|Should fix|Nice to have>: ...', "
                              f"with its dash at the margin: {line.strip()[:60]}")
        for item in bullets(body):
            match = FINDING.match(item)
            if not match:
                faults.append(f"round {number}: not a finding in the form "
                              f"'- R{number}.<k> <Must fix|Should fix|Nice to have>: ...': {item[:60]}")
            elif int(match.group(1)) != number:
                faults.append(f"finding R{match.group(1)}.{match.group(2)} sits under round {number}")
            elif len(ONE.findall(item)) > 1:
                faults.append(f"finding R{match.group(1)}.{match.group(2)}: more than one finding in a bullet. Give each its own")
            elif not ANSWER.search(item):
                faults.append(f"finding R{match.group(1)}.{match.group(2)} has no answer: "
                              "Fixed in `<commit>`, or Rejected: <reason>")
    last, body = found[-1]
    clean = "No findings." in body and not bullets(body)
    if not clean:
        if last < MAX_ROUNDS:
            faults.append(f"the rounds stop at round {last}, which had findings: run another round")
        elif not STOPPED.search(appendix):
            faults.append("round 10 had findings: write Stopped at round 10: and what is left for the owner")
    return faults


def main(argv):
    if len(argv) != 2:
        print(__doc__.strip().splitlines()[2], file=sys.stderr)
        return 2
    path = Path(argv[1])
    try:
        text = path.read_text().replace("\r\n", "\n")
    except OSError as err:
        print(f"{argv[1]}: cannot read the merge doc: {err.strerror}", file=sys.stderr)
        return 2
    except UnicodeDecodeError:
        print(f"{argv[1]}: cannot read the merge doc: it is not UTF-8 text", file=sys.stderr)
        return 2
    rules = read_settings(str(path.resolve().parent), os.environ)["done"]
    skipped = []
    faults = check_opening(text) + check_done(text, rules, skipped) + check_rounds(text)
    if faults:
        print(f"{argv[1]}: {len(faults)} faults, so the story does not go to the owner yet")
        for fault in faults:
            print(f"  {fault}")
        return 1
    print(f"{argv[1]}: passes the done gate")
    if skipped:
        print("name each of these to the owner, with its reason, before you ask for the yes. They do not apply:")
        for rule in skipped:
            print(f"  {rule}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
