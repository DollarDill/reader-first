"""Read a log that a doc keeps as a Markdown table, and fail closed: name each part that cannot be read.

Used by the scope log check (skills/scope-gate) and the retro check (skills/learning).
"""
import re

DELIMITER = re.compile(r"\|?[ :]*-[-| :]*")
FENCE = re.compile(r" {0,3}(`{3,}|~{3,})(.*)")
PIPE = re.compile(r"(?<!\\)\|")


def cells(line):
    return [c.strip() for c in PIPE.split(line.strip().removeprefix("|").removesuffix("|"))]


def plain(header):
    return [re.sub(r"[*_`]", "", cell).strip().lower() for cell in header]


def without_code_blocks(text):
    """The text with each code block blanked, and whether the last one never closes."""
    kept, fence = [], ""
    for line in text.splitlines():
        match = FENCE.fullmatch(line)
        if fence:
            if match and match[1].startswith(fence) and not match[2].strip():
                fence = ""
            kept.append("")
        elif match:
            fence = match[1]
            kept.append("")
        else:
            kept.append(line)
    return "\n".join(kept), bool(fence)


def read_log(text, columns, marks):
    """The rows of each table with these columns, whether there is one, and the faults of what cannot be read.

    marks: the column names that show that a table is meant as this log, even when its header differs.
    """
    text, is_open = without_code_blocks(text)
    lines = [re.sub(r"^[\s>]+", "", line) for line in text.splitlines()] + [""]
    faults = ["a code block never closes, so what follows it is not read"] if is_open else []
    rows, header, found = [], None, False
    for line, after in zip(lines, lines[1:]):
        if not line:
            header = None
        elif header is None and "|" in line and DELIMITER.fullmatch(after):
            header = plain(cells(line))
            is_log = header == plain(columns)
            found = found or is_log
            if not is_log and any(mark in cell for mark in marks for cell in header):
                faults.append(f"a table of this log has another header: use | {' | '.join(columns)} |")
        elif header is None:
            # A row with no outer pipe looks like a doc's "Owner | Date | Status" line, which sits above the log.
            pipes = len(PIPE.findall(re.sub(r"`[^`]*`", "", line)))
            if line.startswith("|") or (found and pipes >= len(columns) - 1):
                faults.append(f"a row sits outside a table, so it is not read: {cells(line)[0]}")
        elif header == plain(columns) and not DELIMITER.fullmatch(line):
            rows.append(cells(line))
    return rows, found, faults
