"""Withhold each line of a handoff that looks like a credential, before anyone reads or links the handoff.

Usage: python3 handoff_guard.py <handoff.md>

The guard reuses the credential pattern of the plugin's settings hook (skills/writing-standard/scripts/
ways_of_working.py). It replaces each matching line in place with a note that names the line as withheld, and
prints the line numbers, never the line. A handoff names the file and the variable that hold a credential instead.
It exits 0, so the skill goes on to link the handoff.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "writing-standard" / "scripts"))
from ways_of_working import CREDENTIAL  # noqa: E402

NOTE = "[withheld: this line looked like a credential. Name the file and the variable that hold it instead.]"


def guard(path):
    """Rewrite the file without credential-shaped lines. Returns the 1-based numbers of the lines withheld."""
    lines = path.read_text(encoding="utf-8").split("\n")
    hits = [n for n, line in enumerate(lines, 1) if CREDENTIAL.search(line)]
    if hits:
        for n in hits:
            lines[n - 1] = NOTE
        path.write_text("\n".join(lines), encoding="utf-8")
    return hits


def main(argv):
    if len(argv) != 1:
        print("usage: handoff_guard.py <handoff.md>")
        return 2
    hits = guard(Path(argv[0]))
    print(f"withheld line {', line '.join(map(str, hits))}: each looked like a credential" if hits
          else "no credential-shaped line")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
