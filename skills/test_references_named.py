"""Each document type names its References section, and so does the research guide's Report step.

Rule 6.7 (The References list) and the page order (5.1) require a References section in every document.
An agent that follows only a type file, or only section 8 of the research guide, must still meet that
rule. This test checks that each type file names References and links rule 6.7 after its body sections,
and that section 8 of the research guide names References beside the inline links.

Run: uv run -q --no-project --with pyyaml python -m unittest skills/test_references_named.py
"""
import re
import unittest
from pathlib import Path

SKILLS = Path(__file__).resolve().parent
TYPES = sorted((SKILLS / "write-doc/references/types").glob("*.md"))
# A page of a codebase's docs has no References section (section 9.13): its links sit in the text.
# Nor has a merge doc (section 9.11), which fits on one screen.
DOCUMENTS = [p for p in TYPES if p.stem not in ("codebase-docs", "merge-doc")]
GUIDE = SKILLS / "research-sources/references/research-guide.md"
RULE_67 = "evidence.md#67-the-references-list"


def section(text, heading_prefix):
    """The text under the "## <heading_prefix>..." heading, up to the next "## " heading."""
    match = re.search(rf"(?m)^## {re.escape(heading_prefix)}.*$", text)
    if not match:
        return ""
    rest = text[match.end():]
    nxt = re.search(r"(?m)^## ", rest)
    return rest[:nxt.start()] if nxt else rest


def references_lines(text):
    """The lines that name References and link rule 6.7."""
    return [i for i, line in enumerate(text.splitlines()) if "References" in line and RULE_67 in line]


class TypeFilesNameReferences(unittest.TestCase):
    def test_there_are_type_files(self):
        self.assertGreaterEqual(len(TYPES), 8)

    def test_each_type_file_names_references_and_links_rule_67(self):
        for path in DOCUMENTS:
            with self.subTest(type=path.stem):
                self.assertTrue(references_lines(path.read_text()),
                                f"{path.name} names no References section linked to {RULE_67}")

    def test_the_references_line_follows_the_body_sections(self):
        for path in DOCUMENTS:
            lines = path.read_text().splitlines()
            starts = [i for i, line in enumerate(lines)
                      if line.startswith("Body sections") or "has no fixed sections" in line]
            with self.subTest(type=path.stem):
                self.assertTrue(starts, f"{path.name} has no body-sections lead-in")
                refs = references_lines(path.read_text())
                self.assertTrue(refs and max(refs) > starts[0],
                                f"{path.name} names References only before its body sections")


class ReportStepNamesReferences(unittest.TestCase):
    def test_section_8_names_references_and_links_rule_67(self):
        report = section(GUIDE.read_text(), "8 ")
        self.assertTrue(report, "the research guide has no section 8")
        self.assertIn("References", report)
        self.assertIn("#67-the-references-list", report)

    def test_section_8_keeps_the_inline_links_beside_the_list(self):
        report = section(GUIDE.read_text(), "8 ")
        bullet = next((b for b in report.splitlines() if "References" in b), "")
        self.assertRegex(bullet, r"(?i)link", "the References bullet does not say the inline links stay")


if __name__ == "__main__":
    unittest.main()
