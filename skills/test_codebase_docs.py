"""The docs of a codebase are document types of the writing standard: a README, three C4 pages, an install page and a
how-to guide.

They share one type file, section 9.13, as they share one page form: a public page has no owner line, section numbers,
Contents list, takeaway callouts or References. scan_check.py tests that form with --page "<type>". The path and the
templates were first proven on the docs of beads-superpowers.

Run: python3 -m unittest skills/test_codebase_docs.py
"""
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILLS = Path(__file__).resolve().parent
TYPE = SKILLS / "write-doc/references/types/codebase-docs.md"
TEMPLATES = SKILLS / "write-doc/assets/templates"
RULES = SKILLS / "writing-standard/references/rules.md"
CLASSIFY = SKILLS / "choose-doc-type/references/classify.md"
FIGURES = SKILLS / "draw-figure/references/figures.md"
SCAN = SKILLS / "writing-standard/scripts/scan_check.py"
# type name: (template, words at most, or None)
PAGES = {
    "README": ("repository-readme", 500),
    "Context page": ("context-page", 300),
    "Containers page": ("containers-page", 500),
    "Component page": ("component-page", 500),
    "Install page": ("install-page", None),
    "How-to guide": ("how-to-guide", 400),
}


def without_comments(text):
    return re.sub(r"<!--.*?-->", "", text, flags=re.S)


class CodebaseDocs(unittest.TestCase):
    def test_each_page_is_a_type_with_its_reader_and_length(self):
        rules = RULES.read_text()
        for name, (_, limit) in PAGES.items():
            with self.subTest(page=name):
                row = re.search(rf"^\| \[{name}\]\(\.\./\.\./write-doc/references/types/codebase-docs\.md#913-codebase-docs\) "
                                r"\| ([^|]+) \| ([^|]+) \| ([^|]+) \|$", rules, re.M)
                self.assertTrue(row, "a row in the types table")
                self.assertIn(str(limit) if limit else "No limit", row.group(3))

    def test_each_page_has_its_lead_figure_in_the_figures_table(self):
        for name in PAGES:
            with self.subTest(page=name):
                row = re.search(rf"^\| {name} \| ([^|]+) \|", FIGURES.read_text(), re.M)
                self.assertTrue(row and row.group(1) != "None")

    def test_classify_leads_to_each_page(self):
        text = CLASSIFY.read_text().lower()
        for name in PAGES:
            with self.subTest(page=name):
                self.assertRegex(text, rf"\| an? [^|]*{name.lower()}|\| [^|]*, or an? {name.lower()}")
        self.assertNotIn("does not cover how-to guides", text)

    def test_each_template_opens_with_its_figure_and_keeps_the_page_form(self):
        guide = (TEMPLATES / "README.md").read_text()
        for name, (file, _) in PAGES.items():
            with self.subTest(page=name):
                self.assertIn(f"| `{file}.md` | {name} |", guide)
                text = without_comments((TEMPLATES / f"{file}.md").read_text())
                self.assertIn(".drawio.svg)", text.split("\n## ")[0], "the lead figure sits above the first section")
                self.assertNotRegex(text, r"(?m)^(Owner:|Contents:|> \[!IMPORTANT\]|## References|## \d+(\.\d+)? |#+ Figure \d)")

    def test_no_template_is_named_like_the_guide_to_the_folder(self):
        # macOS folds case, so readme.md and README.md would be one file.
        names = [p.name.lower() for p in TEMPLATES.iterdir()]
        self.assertEqual(len(names), len(set(names)))
        self.assertIn("readme.md", names)

    def test_the_c4_rules_keep_the_two_way_arrows(self):
        self.assertRegex(TYPE.read_text(), r"one arrow with two heads")

    def test_a_filled_template_passes_the_scan(self):
        for name, (file, _) in PAGES.items():
            with self.subTest(page=name), tempfile.TemporaryDirectory() as tmp:
                text = without_comments((TEMPLATES / f"{file}.md").read_text())
                text = re.sub(r"\]\([^)]*\)", "](a.drawio.svg)", text)
                doc = Path(tmp) / "page.md"
                doc.write_text(re.sub(r"<([^<>]*)>", "word", text))
                out = subprocess.run([sys.executable, str(SCAN), "--page", name, str(doc)], capture_output=True, text=True,
                                     env=dict(os.environ, XDG_CONFIG_HOME=os.devnull))
                self.assertEqual(out.returncode, 0, out.stderr)
                body = out.stdout.split("  first lines:")[0]
                self.assertNotRegex(body, r"(?m)^  (page|figure|number|contents|takeaway|references|bold|name|acronym)\b")

    def test_the_skills_that_write_and_review_run_the_page_scan(self):
        self.assertIn('--page "<type>"', (SKILLS / "write-doc/SKILL.md").read_text())
        self.assertIn('--page "<type>"', (SKILLS / "review-doc/references/review.md").read_text())

    def test_the_readme_template_is_named_where_its_type_would_find_the_guide(self):
        # `assets/templates/<type>.md` for the type README is the guide to the folder.
        self.assertIn("repository-readme.md", (SKILLS / "write-doc/SKILL.md").read_text())
        self.assertIn("codebase-docs.md", (SKILLS / "review-doc/SKILL.md").read_text())

    def test_each_rule_of_an_internal_document_that_a_page_drops_says_so(self):
        for path in ("writing-standard/references/common.md", "writing-standard/references/rules.md",
                     "review-doc/references/review.md", "publish-doc/references/publish.md", "publish-doc/SKILL.md"):
            with self.subTest(file=path):
                self.assertIn("a codebase's docs", (SKILLS / path).read_text())

    def test_the_writing_standard_loads_for_a_readme(self):
        description = next(l for l in (SKILLS / "writing-standard/SKILL.md").read_text().splitlines()
                           if l.startswith("description:"))
        self.assertIn("README", description)


if __name__ == "__main__":
    unittest.main()
