"""Tests for number_references.py. Run: python3 -m unittest discover -s <skill>/scripts"""
import pathlib
import subprocess
import sys
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).with_name("number_references.py")


def renumber(text):
    with tempfile.TemporaryDirectory() as d:
        doc = pathlib.Path(d) / "doc.md"
        doc.write_text(text)
        out = subprocess.run([sys.executable, str(SCRIPT), str(doc)], capture_output=True, text=True)
        return out, doc.read_text() if out.returncode == 0 else None


class NumberReferencesCheck(unittest.TestCase):
    def test_a_document_with_no_references_section_gets_a_plain_message(self):
        out, _ = renumber("# Handoff: cart\n\n## Right now\nSee [the code](https://example.com/a).\n")
        self.assertEqual(out.returncode, 1)
        self.assertIn("no References section", out.stderr)
        self.assertNotIn("Traceback", out.stderr)

    def test_a_table_in_a_later_section_is_left_alone(self):
        text = ("# H\n\nSee [a](https://example.com/a).\n\n## References\n\n- [a](https://example.com/a)\n\n"
                "## Appendix\n\n| Name | Count |\n|---|---|\n| [a](https://example.com/a) | 1 |\n| b | 2 |\n")
        with tempfile.TemporaryDirectory() as d:
            doc = pathlib.Path(d) / "doc.md"
            doc.write_text(text)
            out = subprocess.run([sys.executable, str(SCRIPT), str(doc)], capture_output=True, text=True)
            self.assertIn("no table in the References section", out.stderr)
            self.assertEqual(doc.read_text(), text)

    def test_a_table_with_no_space_after_its_pipes_is_numbered(self):
        out, _ = renumber("# H\n\nSee [a](https://example.com/a).\n\n## References\n\n|#|Source|Version|\n|---|---|---|\n|1|[a](https://example.com/a)|2|\n")
        self.assertEqual(out.returncode, 0, out.stderr)

    def test_a_references_list_with_no_table_or_only_in_code_gets_a_plain_message(self):
        for text, says in (("# H\n\n## References\n\n- [a](https://example.com/a)\n", "no table"),
                           ("# H\n\n```\n## References\n```\n\nText.\n", "no References section")):
            with self.subTest(says=says):
                out, _ = renumber(text)
                self.assertEqual(out.returncode, 1)
                self.assertIn(says, out.stderr)
                self.assertNotIn("Traceback", out.stderr)

    def test_numbers_a_two_source_table_in_link_order(self):
        text = (
            "# Doc\n\n"
            "Read [the second source](https://example.com/b) and [the first source](https://example.com/a).\n\n"
            "## References\n\n"
            "| # | Source | Publisher | Version |\n"
            "|---|---|---|---|\n"
            "| 1 | [the first source](https://example.com/a) | Example | Read 2026-11-16 |\n"
            "| 2 | [the second source](https://example.com/b) | Example | Read 2026-11-16 |\n"
        )
        out, result = renumber(text)
        self.assertEqual(0, out.returncode, out.stdout + out.stderr)
        self.assertIn("2 sources numbered", out.stdout)
        lines = result.splitlines()
        table = [l for l in lines if l.startswith("| ")]
        self.assertIn("| 1 | [the second source](https://example.com/b) | Example | Read 2026-11-16 |", table)
        self.assertIn("| 2 | [the first source](https://example.com/a) | Example | Read 2026-11-16 |", table)

    def test_fails_when_a_linked_source_has_no_row(self):
        text = (
            "# Doc\n\n"
            "Read [the missing source](https://example.com/c).\n\n"
            "## References\n\n"
            "| # | Source | Publisher | Version |\n"
            "|---|---|---|---|\n"
        )
        out, result = renumber(text)
        self.assertNotEqual(0, out.returncode)
        self.assertIn("no row for", out.stdout + out.stderr)


if __name__ == "__main__":
    unittest.main()


class NumberReferencesBugs(unittest.TestCase):
    """Plan 1, task 1: the numberer's crashes on an angle-bracket link and on a 3-column table."""

    def test_angle_bracket_link_is_counted_once_and_does_not_crash(self):
        text = (
            "# Doc\n\nRead [the playbook](<../a b.md>) and [it again](<../a b.md>).\n\n## References\n\n"
            "| # | Source | Publisher | Version |\n|---|---|---|---|\n"
            "| 1 | [The playbook](<../a b.md>) | This repository | Branch `main` |\n"
        )
        out, result = renumber(text)
        self.assertEqual(0, out.returncode, out.stdout + out.stderr)
        self.assertIn("1 sources numbered", out.stdout)

    def test_three_column_table_keeps_its_columns(self):
        text = (
            "# Doc\n\nRead [b](https://example.com/b) and [a](https://example.com/a).\n\n## References\n\n"
            "| # | Source | Version |\n|---|---|---|\n"
            "| 1 | [a](https://example.com/a) | Read 2026-12-19 |\n"
            "| 2 | [b](https://example.com/b) | Read 2026-12-19 |\n"
        )
        out, result = renumber(text)
        self.assertEqual(0, out.returncode, out.stdout + out.stderr)
        table = [l for l in result.splitlines() if l.startswith("| ")]
        self.assertEqual("| # | Source | Version |", table[0])
        self.assertIn("| 1 | [b](https://example.com/b) | Read 2026-12-19 |", table)
        self.assertIn("| 2 | [a](https://example.com/a) | Read 2026-12-19 |", table)
