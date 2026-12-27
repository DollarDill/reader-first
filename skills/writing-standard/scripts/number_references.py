"""Rebuild a markdown document's References table: number each source, in the order of its first link.

Usage: python3 number_references.py <file.md> [extra-rows.json]
extra-rows.json maps a link target to [title, publisher, version] for a source that has no row yet.
Fails if a linked source has no row and no extra entry.
"""
import json
import os
import re
import sys
from urllib.parse import unquote

LINK = re.compile(r"(?<!!)\[([^\]]*)\]\((<[^>]+>|[^)\s]+)\)")


def key(target, base):
    if target.startswith("<") and target.endswith(">"):
        target = target[1:-1]
    if target.startswith("#") or target.startswith("mailto:"):
        return None
    if re.match(r"^[a-z]+://", target):
        return target.split("#")[0].rstrip("/")
    return os.path.normpath(os.path.join(base, unquote(target.split("#")[0])))


path = sys.argv[1]
extra = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else {}
base = os.path.dirname(path)
lines = open(path).read().split("\n")
refs, fenced = [], False
for i, line in enumerate(lines):
    if line.lstrip().startswith("```"):
        fenced = not fenced
    elif not fenced and re.match(r"^#{1,2} (\d+ )?References\s*$", line):
        refs.append(i)
if not refs:
    sys.exit(f"{path}: no References section, so there is nothing to number")
ref_at = refs[-1]
# Only a table of the References section itself: a table in a later section is not this script's to change.
end = next((i for i in range(ref_at + 1, len(lines)) if re.match(r"^#{1,6} ", lines[i])), len(lines))
table_start = next((i for i in range(ref_at, end) if lines[i].startswith("|")), None)
if table_start is None:
    sys.exit(f"{path}: no table in the References section, so there is nothing to number")

order, in_code = [], False
for line in lines[:ref_at]:
    if line.startswith("```"):
        in_code = not in_code
        continue
    if in_code:
        continue
    for _, target in LINK.findall(re.sub(r"`[^`]*`", "", line)):
        k = key(target, base)
        if k and k not in order:
            order.append(k)

table_end = table_start
while table_end < len(lines) and lines[table_end].startswith("|"):
    table_end += 1
# The table keeps its own columns, such as # | Source | Version, or # | Source | Publisher | Version.
header = [c.strip() for c in lines[table_start].strip().strip("|").split("|")]
columns = header[1:] if header and header[0] == "#" else header
rows = {}
for line in lines[table_start + 2:table_end]:
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if cells and re.fullmatch(r"\d+", cells[0]):
        cells = cells[1:]
    m = LINK.search(cells[0])
    if m:
        rows[key(m.group(2), base)] = cells
for target, (title, publisher, version) in extra.items():
    by_name = {"Source": f"[{title}]({target})", "Publisher": publisher, "Version": version}
    rows.setdefault(key(target, base), [by_name.get(c, "None") for c in columns])

missing = [k for k in order if k not in rows]
if missing:
    sys.exit("no row for: " + ", ".join(missing))
dropped = [k for k in rows if k not in order]
out = ["| # | " + " | ".join(columns) + " |", "|" + "---|" * (len(columns) + 1)]
out += [f"| {n} | " + " | ".join(rows[k]) + " |" for n, k in enumerate(order, 1)]
lines[table_start:table_end] = out
open(path, "w").write("\n".join(lines))
print(f"{len(order)} sources numbered; rows dropped (no longer linked): {dropped or 'none'}")
