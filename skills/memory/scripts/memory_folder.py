"""Check a Claude Code memory folder, and snapshot it before a sweep applies its changes.

Usage: python3 memory_folder.py check <memory folder>
       python3 memory_folder.py snapshot <memory folder>

check: a note loads at the next session start only through the folder's index, MEMORY.md. The check fails when a
note is missing from the index, when an index line names no note, when a note's header lacks a name, a description
or a type, or when a line looks like a credential. It names the file, never the line. Exit 1 on a fault.

snapshot: copies the folder to memory-snapshots/<UTC time>/ beside it, outside the folder, so the copy never loads.
The sweep's rollback is to copy the snapshot back.
"""
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "writing-standard" / "scripts"))
from ways_of_working import CREDENTIAL  # noqa: E402

INDEX = "MEMORY.md"
LINK = re.compile(r"\]\(([^)#\s]+\.md)\)")


def header(text):
    """The frontmatter's lines, or [] when the note has none."""
    if not text.startswith("---\n"):
        return []
    end = text.find("\n---", 4)
    return text[4:end].splitlines() if end > 0 else []


def faults(folder):
    folder = Path(folder)
    out = []
    index_path = folder / INDEX
    index = index_path.read_text(encoding="utf-8", errors="replace") if index_path.is_file() else ""
    if not index:
        out.append(f"{INDEX}: missing or empty, so no note loads at the next start")
    listed = set(LINK.findall(index))
    notes = sorted(p.name for p in folder.glob("*.md") if p.name != INDEX)
    for name in notes:
        text = (folder / name).read_text(encoding="utf-8", errors="replace")
        if name not in listed:
            out.append(f"{name}: not listed in {INDEX}, so it never loads")
        head = header(text)
        for field in ("name", "description", "type"):
            if not any(re.match(rf"^\s*{field}:\s*\S", line) for line in head):
                out.append(f"{name}: its header has no {field}")
        if CREDENTIAL.search(text):
            out.append(f"{name}: holds a line that looks like a credential. Remove it, and name the file and the "
                       f"variable that hold the credential instead")
    for name in sorted(listed - set(notes)):
        out.append(f"{INDEX}: lists {name}, which does not exist")
    return out


def snapshot(folder):
    folder = Path(folder).resolve()
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H%M%S%fZ")
    dest = folder.parent / "memory-snapshots" / stamp
    shutil.copytree(folder, dest)
    return dest


def main(argv):
    if len(argv) != 2 or argv[0] not in ("check", "snapshot"):
        print(__doc__.split("\n\n")[1])
        return 2
    if argv[0] == "snapshot":
        print(f"snapshot: {snapshot(argv[1])}")
        return 0
    found = faults(argv[1])
    for line in found:
        print(line)
    print(f"{len(found)} fault(s)" if found else "the folder is well formed: every note is indexed")
    return 1 if found else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
