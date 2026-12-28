"""Tests for scan_check.py: the spelling check and the repeated-fault checks.

Run: python3 -m unittest discover -s <skill>/scripts
"""
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).with_name("scan_check.py")

HEADER = "# Title\n\nOwner: D. Frawley | Date: 2026-11-16 | Review by: 2027-02-16 | Status: DRAFT | Reader: the approver\n\n"
PRONOUN_HEADER = HEADER.replace("the approver", "the approver and the engineers she leads")


def isolated_env(folder, home=None):
    """The environment for one run: HOME is a test folder, so the owner's own settings file is never read."""
    env = {k: v for k, v in os.environ.items() if k not in ("XDG_CONFIG_HOME", "HOME")}
    env["HOME"] = str(home or pathlib.Path(folder) / "no-home")
    return env


def run(body, *flags, header=HEADER):
    with tempfile.TemporaryDirectory() as d:
        doc = pathlib.Path(d) / "doc.md"
        doc.write_text(header + body)
        if "--publish" in flags:
            (pathlib.Path(d) / "other.md").write_text("# Other\n")
        out = subprocess.run([sys.executable, str(SCRIPT), *flags, str(doc)], capture_output=True, text=True,
                             env=isolated_env(d))
        return out.stdout


def spelling_hits(text):
    out = run(text, header="")
    return [line for line in out.splitlines() if line.strip().startswith("spelling")]


class SpellingCheck(unittest.TestCase):
    def test_flags_british_spellings_in_prose(self):
        hits = spelling_hits("# Doc\n\nThe colour and the licence need a summarised catalogue.\n")
        self.assertEqual(4, len(hits), hits)

    def test_passes_us_spellings_and_the_noun_emphasis(self):
        self.assertEqual([], spelling_hits("# Doc\n\nThe color, the license, the catalog and some emphasis.\n"))

    def test_skips_code_quotes_and_link_targets(self):
        text = ('# Doc\n\nRun `colour --licence`. The title is "Organise your colours".\n'
                "See [the guide](https://example.com/colour-licence).\n\n```\ncolour = 1\n```\n")
        self.assertEqual([], spelling_hits(text))


class RepeatedFaultsCheck(unittest.TestCase):
    def test_planted_faults_are_found(self):
        out = run("\n".join([
            "The rotator stops because a run fails.",
            "We ask KFS to approve the roles.",
            "Your comment says the reason is weak.",
            "The plan clearly describes it.",
            "Each engineer runs his own tests.",
            "J. Smith approves the change.",
            "The claim is in section 3.4 of the plan.",
            "The rotator owns C-07.",
            "The figure uses one colour.",
            "",
            "| Option | Account |",
            "|---|---|",
            "| 2. Separate rotator container, own image (Plan v2) | Own service account |",
            "",
            "Your [public comment](https://example.com/c) says the reason is weak.",
            "",
        ]), header=PRONOUN_HEADER)
        for expected in ["pronoun L3: 'she'", "voice L5: 'because'", "voice L6: 'We ask'",
                         "voice L7: 'Your comment'", "voice L8: 'clearly'", "pronoun L9: 'his'",
                         "name L10: 'J. Smith'", "cite L11: 'section 3.4'", "code L12: 'C-07'",
                         "spelling L13: 'colour'", "acronym L6: 'KFS'", "cite L17: '(Plan v2)'",
                         "voice L19: 'Your [public comment'"]:
            self.assertIn(expected, out, expected)

    def test_allowed_places_are_skipped(self):
        out = run("\n".join([
            "The Kestrel Freight team (KFS) reviews it.",
            "The rule bans `because` and the quote \"we ask\".",
            "The claim is in [section 3.4](https://example.com/plan#3-4), and [D-07](#d-07) is the choice.",
            "Read the [color guide](https://example.com/use-of-colour.html). Not \"Send it to the OGS.\"",
            "",
            "| Code | Owner | Meaning |",
            "|---|---|---|",
            "| D-07 | J. Smith | The choice |",
            "",
            "### A. Method",
            "",
            "### EV-01 Five functions called the key",
            "",
            "```",
            "because he said so in section 2, C-08",
            "```",
            "",
            "## References",
            "",
            "| # | Source | Publisher | Version |",
            "|---|---|---|---|",
            "| 1 | [Why we ask because](https://example.com) | Example | Read 2026-11-16 |",
            "",
        ]))
        for fault in ("voice", "pronoun", "name", "cite", "code", "acronym", "spelling"):
            self.assertNotIn(f"  {fault} L", out, out)

    def test_publish_flags_local_links(self):
        out = run("See [the notes](other.md) and [the guide](https://example.com).\n", "--publish")
        self.assertIn("local L5: 'other.md'", out)
        self.assertNotIn("example.com", out.split("local")[-1])


SECTIONS = "".join(f"## {i} Part {i}\n\n> [!IMPORTANT]\n> Point {i}.\n\n" for i in range(1, 10))


class ContentsListCheck(unittest.TestCase):
    def test_contents_list_one_section_to_a_line_passes_and_skips_the_list_limit(self):
        items = "".join(f"- [{i} Part {i}](#{i}-part-{i})\n" for i in range(1, 10))
        out = run("Main point.\n\nContents:\n\n" + items + "\n" + SECTIONS)
        self.assertNotIn("  contents", out)
        self.assertNotIn("  list L", out)

    def test_flat_contents_line_is_flagged(self):
        out = run("Main point.\n\nContents: [1 Part 1](#1-part-1) | [2 Part 2](#2-part-2)\n\n" + SECTIONS)
        self.assertIn("contents L7: the sections sit on one line", out)


GOOD_FINDING = [
    "### F1. The job runs once a day",
    "",
    "HIGH: the schedule and the run log agree.",
    "",
    "Why it matters: a missed run waits a day.",
    "",
    "- The schedule fires at 02:00 UTC ([schedule](https://example.com/s)).",
    "- The log shows one run each day ([log](https://example.com/l)).",
    "",
    "```text",
    "scheduler --> job",
    "```",
    "",
]


def research(main_point, findings, implications):
    return "\n".join(main_point + ["", "Contents: [1 Findings](#1-findings)", "", "## 1 Findings", "",
                                   "> [!IMPORTANT]", "> The job runs once a day.", ""]
                     + findings + ["---", "", "## 2 Implications", "", "> [!IMPORTANT]",
                                   "> A missed run waits a day.", ""] + implications)


class ResearchDocumentShapeCheck(unittest.TestCase):
    def test_research_shape_faults_are_found(self):
        bad = [
            "### F2. The job retries twice",
            "",
            "The job retries twice, as its settings set, and each retry waits ten minutes "
            "([settings](https://example.com/c)).",
            "",
            "- Retries: 2.",
            "",
        ]
        out = run(research(["The job runs once a day."], GOOD_FINDING + bad, ["- Recommended: keep the schedule."]))
        self.assertIn("research: no findings table in the main point", out)
        self.assertIn("the first line gives no HIGH, MEDIUM or LOW confidence", out)
        self.assertIn("the line after the confidence does not start \"Why it matters:\"", out)
        self.assertIn("1 evidence bullets, not 2 to 5", out)
        self.assertIn("a paragraph in a finding", out)
        self.assertIn("'Recommended' in Implications", out)
        self.assertNotIn("'F1. The job", out, out)

    def test_research_shape_passes_when_followed(self):
        table = ["The job runs once a day.", "", "| Finding | Confidence | Why it matters |", "|---|---|---|",
                 "| [F1. The job runs once a day](#f1-the-job-runs-once-a-day) | HIGH | A missed run waits a day |"]
        out = run(research(table, GOOD_FINDING,
                           ["- A missed run waits a day ([F1](#f1-the-job-runs-once-a-day))."]))
        self.assertNotIn("  research", out, out)

    def test_research_length_skips_a_vertical_contents_list(self):
        table = ["The job runs once a day.", "", "| Finding | Confidence | Why it matters |", "|---|---|---|",
                 "| [F1. The job runs once a day](#f1-the-job-runs-once-a-day) | HIGH | A missed run waits a day |"]
        contents = ["", "Contents:", ""] + [f"- [1 Findings, with a long and descriptive name number {i}](#1-findings)"
                                             for i in range(60)]
        filler = ["- " + " ".join(["word"] * 600) + " ([F1](#f1-the-job-runs-once-a-day))."]
        doc = research(table + contents, GOOD_FINDING, filler).replace("Contents: [1 Findings](#1-findings)\n", "")
        out = run(doc)
        self.assertNotIn("over 750", out, out)

    def test_links_in_code_blocks_are_not_checked(self):
        out = run("```markdown\n[F1](#no-such-heading)\n```\n")
        self.assertIn("broken anchors []", out, out)


class NoReferencesMode(unittest.TestCase):
    def run_document(self, *flags):
        with tempfile.TemporaryDirectory() as d:
            a, b = pathlib.Path(d) / "a.md", pathlib.Path(d) / "b.md"
            a.write_text("# Part A\n\nContents: [1 Start](#1-start)\n\n## 1 Start\n\n"
                         "> [!IMPORTANT]\n> Point A.\n\nSee [part B](b.md).\n")
            b.write_text("# Part B\n\nContents: [1 Finish](#1-finish)\n\n## 1 Finish\n\n"
                         "> [!IMPORTANT]\n> Point B.\n\nSee [part A](a.md).\n")
            out = subprocess.run([sys.executable, str(SCRIPT), *flags, str(a), str(b)],
                                 capture_output=True, text=True)
            return out.stdout

    def test_no_references_skips_references_test(self):
        out = self.run_document("--document", "--no-references")
        self.assertNotIn("references:", out)
        self.assertIn("== document of 2 files", out)

    def test_document_mode_still_checks_references(self):
        out = self.run_document("--document")
        self.assertIn("references:", out)


class PooledAcronymExpansion(unittest.TestCase):
    A = "# Part A\n\nA product requirements document (PRD) states the need.\n"
    B = "# Part B\n\nThe PRD lists the goals.\n"

    def acronym_lines(self, *flags):
        with tempfile.TemporaryDirectory() as d:
            a, b = pathlib.Path(d) / "a.md", pathlib.Path(d) / "b.md"
            a.write_text(self.A)
            b.write_text(self.B)
            out = subprocess.run([sys.executable, str(SCRIPT), *flags, str(a), str(b)],
                                 capture_output=True, text=True).stdout
            return [l for l in out.splitlines() if l.strip().startswith("acronym")]

    def test_document_mode_pools_expansions_across_files(self):
        self.assertEqual(self.acronym_lines("--document", "--no-references"), [])

    def test_single_file_mode_still_flags_a_bare_acronym(self):
        hits = self.acronym_lines()
        self.assertEqual(len(hits), 1, hits)
        self.assertIn("'PRD'", hits[0])

    def test_document_mode_flags_an_acronym_expanded_nowhere(self):
        self.A = "# Part A\n\nThe PRD states the need.\n"
        self.assertEqual(len(self.acronym_lines("--document", "--no-references")), 2)


def typed(title_type, body_words, appendix_words=0):
    """A document whose title names title_type, with body_words words in its body and appendix_words after it."""
    header = HEADER.replace("# Title", f"# Rollout plan: {title_type}" if title_type else "# Rollout plan")
    # The heading ("1 Plan") and the callout ("[!IMPORTANT]", "Roll out.") count as 5 of the body's words.
    body = "## 1 Plan\n\n> [!IMPORTANT]\n> Roll out.\n\n" + " ".join(["word"] * (body_words - 5)) + "\n"
    if appendix_words:
        body += "\n## Appendix\n\n" + " ".join(["extra"] * appendix_words) + "\n"
    return run(body, header=header)


def length_lines(out):
    return [l for l in out.splitlines() if l.startswith("  length")]


class TypeLengthCheck(unittest.TestCase):
    """Standard 9: each type's length limit counts the words before the Appendix (writing-guide-ivt)."""

    def test_decision_doc_over_its_limit_is_flagged(self):
        self.assertEqual(length_lines(typed("Decision doc", 603)),
                         ["  length: 603 words before the Appendix, over the 600 for a Decision doc: cut it to the "
                          "limit (standard 9)"])

    def test_appendix_words_do_not_count(self):
        self.assertEqual(length_lines(typed("Decision doc", 590, appendix_words=900)),
                         ["  length: 590 words before the Appendix, within the 600 for a Decision doc"])

    def test_type_in_the_title_matches_in_any_case(self):
        self.assertIn("over the 600 for a Decision doc", typed("decision doc", 700))

    def test_the_question_map_does_not_count(self):
        body = ("## 0.5 Open questions\n\n> [!IMPORTANT]\n> One question.\n\n" + " ".join(["map"] * 550) + "\n\n"
                "## 1 Executive summary\n\n> [!IMPORTANT]\n> Decide.\n\n" + " ".join(["word"] * 100) + "\n")
        header = HEADER.replace("# Title", "# Rollout plan: Decision doc")
        lines = length_lines(run(body, header=header))
        self.assertTrue(lines and "within the 600" in lines[0], lines)

    def test_one_pager_title_names_no_type(self):
        self.assertEqual(length_lines(typed("One-pager", 503)), ["  length: 503 words before the Appendix"])

    def test_design_document_names_both_limits(self):
        self.assertEqual(length_lines(typed("Design document", 2400)),
                         ["  length: 2,400 words before the Appendix, over the 750 for a small change, within the "
                          "5,000 for a large project (standard 9)"])

    def test_design_document_over_the_large_limit_is_flagged(self):
        self.assertIn("over the 5,000 for a large project: split the problem (standard 9)",
                      typed("Design document", 5050))

    def test_type_with_no_limit_says_so(self):
        self.assertEqual(length_lines(typed("Threat model", 3000)),
                         ["  length: 3,000 words before the Appendix, no limit for a Threat model"])

    def test_untyped_title_gets_the_count_alone(self):
        self.assertEqual(length_lines(typed(None, 503)), ["  length: 503 words before the Appendix"])

    def test_limits_come_from_the_rules_table(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("scan_check_mod", SCRIPT)
        mod = importlib.util.module_from_spec(spec)
        sys.argv, saved = ["scan_check.py"], sys.argv
        try:
            spec.loader.exec_module(mod)
        finally:
            sys.argv = saved
        limits = mod.type_limits()
        self.assertEqual(limits["decision doc"], ("Decision doc", [600]))
        self.assertNotIn("one-pager", limits)
        self.assertEqual(limits["research document"], ("Research document", [750]))
        self.assertEqual(limits["design document"], ("Design document", [750, 5000]))
        self.assertEqual(limits["prd"], ("PRD", [750]))
        self.assertEqual(limits["brd"], ("BRD", [1000]))
        self.assertEqual(limits["knowledge-sharing explainer"], ("Knowledge-sharing explainer", [1000]))
        self.assertEqual(limits["reference guide"], ("Reference guide", []))
        self.assertEqual(len(limits), 18, sorted(limits))

    def test_titled_research_document_reports_its_length_once(self):
        table = ["The job runs once a day.", "", "| Finding | Confidence | Why it matters |", "|---|---|---|",
                 "| [F1. The job runs once a day](#f1-the-job-runs-once-a-day) | HIGH | A missed run waits a day |"]
        filler = ["- " + " ".join(["word"] * 800) + " ([F1](#f1-the-job-runs-once-a-day))."]
        out = run(research(table, GOOD_FINDING, filler),
                  header=HEADER.replace("# Title", "# Job schedule: Research document"))
        self.assertEqual(out.count("over the 750") + out.count("over 750"), 1, out)
        self.assertIn("over the 750 for a Research document", out)

    def test_document_mode_counts_the_parts_together(self):
        with tempfile.TemporaryDirectory() as d:
            a, b, c = (pathlib.Path(d) / n for n in ("a.md", "b.md", "c.md"))
            a.write_text("# Rollout plan: Decision doc\n\n" + " ".join(["word"] * 350) + "\n")
            b.write_text("# Part two\n\n" + " ".join(["word"] * 350) + "\n\n## Appendix\n\n" + "extra " * 50 + "\n")
            c.write_text("# Part three\n\n" + " ".join(["extra"] * 400) + "\n")
            out = subprocess.run([sys.executable, str(SCRIPT), "--document", "--no-references", str(a), str(b), str(c)],
                                 capture_output=True, text=True).stdout
        self.assertEqual(length_lines(out),
                         ["  length: 700 words before the Appendix, over the 600 for a Decision doc: cut it to the "
                          "limit (standard 9)"])



PAGE = """---
description: One line for the website.
---
<!-- A comment that no reader sees. -->
# Upload a file

Use this to send a file. You get a link at the end.

![Pick a file, send it, then copy the link](https://example.com/upload.svg)

1. Pick a file.

## Undo it

Delete the link. [The other guides](https://example.com/guides) say more.
"""


def page(text, kind="How-to guide"):
    with tempfile.TemporaryDirectory() as d:
        doc = pathlib.Path(d) / "page.md"
        doc.write_text(text)
        return subprocess.run([sys.executable, str(SCRIPT), "--page", kind, str(doc)], capture_output=True, text=True,
                              env=isolated_env(d))


def page_faults(text, kind="How-to guide"):
    head = page(text, kind).stdout.split("  first lines:")[0]
    return [l.strip() for l in head.splitlines() if not re.match(r"^(==|  length:)", l)]


class PageForm(unittest.TestCase):
    """Standard 9.13: a page in the docs of a codebase has its own form, which --page tests."""

    LOCAL = PAGE.replace("https://example.com/upload.svg", "upload.drawio.svg")

    def test_a_page_in_its_form_has_no_fault(self):
        self.assertEqual([], [f for f in page_faults(self.LOCAL) if "broken" not in f])

    def test_the_same_page_without_the_flag_is_tested_as_a_document(self):
        out = run(PAGE, header="")
        for fault in ("no References section", "a body section with no number", "no Contents list"):
            self.assertIn(fault, out)

    def test_the_parts_of_an_internal_document_are_faults(self):
        for part in ("Owner: A | Date: 2026-12-27 | Status: DRAFT", "Contents:\n\n- [Undo it](#undo-it)",
                     "> [!IMPORTANT]\n> The takeaway.", "## 1 First section\n\nText.", "## References\n\nNone",
                     "### Figure 1: The flow\n\nText."):
            with self.subTest(part=part[:20]):
                hits = [f for f in page_faults(self.LOCAL + "\n" + part + "\n") if f.startswith("page L")]
                self.assertEqual(1, len(hits), hits)

    def test_a_numbered_step_heading_is_not_a_section_number(self):
        text = self.LOCAL.replace("## Undo it", "## 1. Undo it")
        for kind in ("How-to guide", "Install page"):
            self.assertEqual([], page_faults(text, kind))
        for kind in ("README", "Containers page"):
            self.assertTrue(any("section number" in f for f in page_faults(text, kind)), kind)

    def test_the_lead_figure_sits_above_the_first_section(self):
        figure = "![Pick a file, send it, then copy the link](upload.drawio.svg)\n"
        for text in (self.LOCAL.replace(figure, ""), self.LOCAL.replace(figure, "") + figure):
            self.assertTrue(any("lead figure" in f for f in page_faults(text)), page_faults(text))

    def test_a_badge_is_not_the_lead_figure(self):
        badge = "[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](https://example.com)"
        text = re.sub(r"!\[Pick.*\)", lambda m: badge, PAGE)
        self.assertTrue(any("lead figure" in f for f in page_faults(text)))

    def test_a_plain_svg_passes_only_when_it_holds_the_draw_io_source(self):
        with tempfile.TemporaryDirectory() as d:
            doc = pathlib.Path(d) / "page.md"
            doc.write_text(self.LOCAL.replace("upload.drawio.svg", "upload.svg"))
            for source, wrong in (('<svg content="&lt;mxfile&gt;"/>', False), ("<svg/>", True)):
                (pathlib.Path(d) / "upload.svg").write_text(source)
                with self.subTest(source=source):
                    for flags, expected in ((["--page", "How-to guide"], wrong), ([], True)):
                        out = subprocess.run([sys.executable, str(SCRIPT), *flags, str(doc)], capture_output=True,
                                             text=True, env=isolated_env(d)).stdout
                        self.assertEqual(expected, "is not a .drawio.svg" in out, out)

    def test_an_image_needs_alt_text(self):
        self.assertTrue(any("no alt text" in f for f in page_faults(re.sub(r"!\[[^\]]*\]", "![]", self.LOCAL))))

    def test_words_leave_out_the_front_matter_and_comments_but_count_tables(self):
        text = self.LOCAL + "\n| A | B |\n|---|---|\n| one | two |\n"
        words = int(re.search(r"length: (\d+) words", page(text).stdout).group(1))
        plain = int(re.search(r"length: (\d+) words", page(self.LOCAL).stdout).group(1))
        self.assertEqual(4, words - plain)
        self.assertNotIn("One line for the website", str(plain))
        self.assertLess(plain, 45)

    def test_the_limit_is_the_types_and_a_readme_counts_no_tables(self):
        long = self.LOCAL + "\n" + "word " * 450 + "\n"
        self.assertIn("over the 400 for a How-to guide", page(long).stdout)
        table = self.LOCAL + "\n| A | B |\n|---|---|\n" + "| one | two three four |\n" * 200
        self.assertIn("within the 500 for a README", page(table, "README").stdout)

    def test_a_letter_that_names_a_part_is_not_a_person(self):
        table = "\n| | What it is |\n|---|---|\n| A. Developer | You |\n"
        self.assertEqual([], page_faults(self.LOCAL + table))
        self.assertTrue(any(f.startswith("name") for f in page_faults(self.LOCAL + "\nAsk J. Smith.\n")))

    def test_code_is_not_read_even_indented_or_with_a_heading_in_it(self):
        code = "   ~~~\n   # clone because he said, colour --licence\n   ~~~\n"
        shell = "```bash\n## a comment\n```\n\n"
        text = self.LOCAL.replace("![Pick", shell + "![Pick") + "\n1. Clone it:\n\n" + code + code.replace("~~~", "```")
        self.assertEqual([], page_faults(text))
        words = r"length: (\d+) words"
        self.assertEqual(3, int(re.search(words, page(text).stdout).group(1))
                         - int(re.search(words, page(self.LOCAL).stdout).group(1)), "1. Clone it:")

    def test_a_comment_that_holds_code_is_not_read(self):
        note = "<!-- note\n```bash\nls\n```\nOwner: A\n\n## 1 Old\n-->\n"
        self.assertEqual([], page_faults(note + self.LOCAL))
        self.assertEqual([], page_faults(self.LOCAL + "\nWrite `<!--` to open a comment.\n"))

    def test_a_heading_that_starts_with_a_count_is_not_numbered(self):
        for heading in ("## 3 ways to install", "## 2026 roadmap", "### 2.1 to 3.0"):
            with self.subTest(heading=heading):
                self.assertEqual([], page_faults(self.LOCAL + "\n" + heading + "\n\nText.\n"))

    def test_other_forms_of_a_contents_list_and_references_are_faults(self):
        for part in ("## Contents", "## Table of contents", "### References", "## References:", "Owner:A"):
            with self.subTest(part=part):
                hits = [f for f in page_faults(self.LOCAL + "\n" + part + "\n\nText.\n") if f.startswith("page L")]
                self.assertEqual(1, len(hits), hits)

    def test_a_reference_guide_can_skip_the_lead_figure(self):
        text = re.sub(r"!\[Pick.*\)", "", self.LOCAL)
        self.assertEqual([], page_faults(text, "Reference guide"))

    def test_an_indented_table_does_not_count_in_a_readme(self):
        table = self.LOCAL + "\n   | A | B |\n   |---|---|\n" + "   | one | two three four |\n" * 200
        self.assertIn("within the 500 for a README", page(table, "README").stdout)

    def test_page_and_document_do_not_mix_and_page_stands_anywhere(self):
        with tempfile.TemporaryDirectory() as d:
            doc = pathlib.Path(d) / "page.md"
            doc.write_text(self.LOCAL)

            def scan(*args):
                return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True,
                                      env=isolated_env(d))
            for args in (("--page", "README", "--document", str(doc)), ("--document", "--page", "README", str(doc))):
                self.assertEqual(2, scan(*args).returncode)
            self.assertEqual(scan("--page", "README", str(doc)).stdout, scan(str(doc), "--page", "README").stdout)

    def test_publish_keeps_the_links_inside_the_repository(self):
        with tempfile.TemporaryDirectory() as d:
            repo = pathlib.Path(d) / "repo"
            (repo / ".git").mkdir(parents=True)
            (repo / "CONTRIBUTING.md").write_text("# Contribute\n")
            (pathlib.Path(d) / "private.md").write_text("# Private\n")
            doc = repo / "README.md"
            doc.write_text(self.LOCAL + "\n[Contribute](CONTRIBUTING.md), and [notes](../private.md).\n"
                           "\n```md\n[z](../code.md)\n```\n")
            out = subprocess.run([sys.executable, str(SCRIPT), "--publish", "--page", "README", str(doc)],
                                 capture_output=True, text=True, env=isolated_env(d)).stdout
        self.assertNotIn("'CONTRIBUTING.md'", out)
        self.assertNotIn("code.md", out)
        self.assertRegex(out, r"local L\d+: '\.\./private\.md'")

    def test_a_title_never_names_a_page_type(self):
        self.assertNotIn("for a How-to guide", run("", header="# Deploys: How-to guide\n\nText.\n"))

    def test_an_unknown_type_stops_and_names_the_types(self):
        out = page(PAGE, "Readme file")
        self.assertEqual(2, out.returncode)
        self.assertIn("How-to guide", out.stderr)


class PageModelWords(unittest.TestCase):
    """Plan 1, task 5: the page model's word rules that a tool can test."""

    def test_by_hand_is_flagged(self):
        out = run("The first run is done by hand, with the owner.\n")
        self.assertEqual(1, len([h for h in hits(out, "voice") if "by hand" in h]), out)


class LetterAndNumberCodes(unittest.TestCase):
    """Plan 1, task 6: letters on parts and numbers on flows replace the C- and NF- codes."""

    def test_component_and_flow_codes_are_retired_even_when_linked(self):
        out = run("The rotator [C-07](#c-07) sends [NF-02](#nf-02) to the IdP.\n\nThe choice [D-07](#d-07) stands.\n")
        retired = [h for h in hits(out, "code") if "letters on parts" in h]
        self.assertEqual(2, len(retired), out)
        self.assertFalse(any("D-07" in h for h in hits(out, "code")), out)


def hits(out, kind):
    return [line for line in out.splitlines() if line.strip().startswith(kind)]


def run_in(files, main, home=None):
    """Write files {name: text} into one folder, and run the checker on files[main]. home: a settings home."""
    with tempfile.TemporaryDirectory() as d:
        for name, text in files.items():
            (pathlib.Path(d) / name).write_text(text)
        out = subprocess.run([sys.executable, str(SCRIPT), str(pathlib.Path(d) / main)], capture_output=True,
                             text=True, env=isolated_env(d, home))
        return out.stdout


class FalseAlarms(unittest.TestCase):
    """Plan 1, task 1: each repro of a checker bug that the startup work and the redone design found."""

    def test_percent_encoded_link_to_a_file_that_exists_is_not_broken(self):
        out = run_in({"doc.md": HEADER + "Read [the playbook](Delivering%20a%20solution.md).\n",
                      "Delivering a solution.md": "# Playbook\n"}, "doc.md")
        self.assertIn("broken files []", out)

    def test_angle_bracket_link_to_a_file_that_exists_is_not_broken(self):
        out = run_in({"doc.md": HEADER + "Read [the playbook](<a b.md>).\n", "a b.md": "# Playbook\n"}, "doc.md")
        self.assertIn("broken files []", out)

    def test_bold_problem_sentence_of_a_house_template_passes(self):
        out = run("### Problem statement\n\n> **A PM gets text-first pages.**\n\nThe **rest** is plain.\n")
        self.assertEqual([], hits(out, "bold") + hits(out, "word"), out)

    def test_one_bold_phrase_in_each_section_passes(self):
        out = run("## 1 One\n\nOnly **the reload step** stops it.\n\n## 2 Two\n\nOnly **the last pod** stays.\n")
        self.assertEqual([], hits(out, "bold") + hits(out, "word"), out)

    def test_second_bold_phrase_in_a_section_is_reported(self):
        for body in ("Only **the reload** stops it.\n\nThen **the pod** stays.\n",
                     "Only **the reload** stops it, and **the pod** stays.\n"):
            out = run("## 1 One\n\n" + body)
            self.assertEqual(1, len(hits(out, "bold")), out)

    def test_bold_label_at_the_start_of_a_line_is_reported(self):
        for start in ("", "- ", "+ ", "1. ", "1) ", "> ", "- [ ] "):
            out = run(f"## 1 One\n\n{start}**Risk:** a reload drops connections.\n")
            self.assertEqual(1, len(hits(out, "bold")), out)

    def test_whole_bold_sentence_is_reported(self):
        for sentence in ("**Do not stop it.**", "**Do not stop it**."):
            out = run(f"## 1 One\n\nThe job runs daily. {sentence}\n")
            self.assertEqual(1, len(hits(out, "bold")), out)

    def test_bold_phrase_that_holds_a_full_stop_or_wraps_passes(self):
        for body in ("Use **version 2.** now.\n", "Only **the reload\nstep** stops it.\n"):
            out = run("## 1 One\n\n" + body)
            self.assertEqual([], hits(out, "bold"), out)

    def test_bold_does_not_hide_a_banned_word_later_in_the_line(self):
        out = run("## 1 One\n\nOnly **the reload** should stop it.\n")
        self.assertEqual(1, len([h for h in hits(out, "word") if "'should'" in h]), out)

    def test_bold_marks_in_code_are_not_bold(self):
        out = run("## 1 One\n\nMatch `**/*.md` and `**/*.py`.\n\n```text\n**a** **b**\n```\n")
        self.assertEqual([], hits(out, "bold"), out)

    def test_expansion_that_runs_on_in_the_parentheses_counts(self):
        out = run("Open it in Visual Studio Code (VS Code). Then VS Code shows the figure.\n")
        self.assertEqual([], [h for h in hits(out, "acronym") if "'VS'" in h], out)

    def test_decimal_section_number_counts_as_a_number(self):
        out = run("Contents:\n\n- [0 Problem](#0-problem)\n- [0.5 Open questions](#05-open-questions)\n\n"
                  "## 0 Problem\n\n> [!IMPORTANT]\n> The problem.\n\n"
                  "## 0.5 Open questions\n\nNo callout here.\n")
        self.assertEqual([], hits(out, "number"), out)
        self.assertEqual(1, len(hits(out, "takeaway")), out)

    def test_link_inside_a_code_span_is_not_tested(self):
        out = run("The repro is `[x](<../a b.md>)` and `[y](missing%20file.md)`.\n")
        self.assertIn("broken files []", out)

    def test_figure_letter_before_a_sentence_is_not_a_name(self):
        out = run("The tasks run from I to J. Each task passes to the next.\n\nJ. Smith approves the change.\n")
        names = hits(out, "name")
        self.assertEqual(1, len(names), out)
        self.assertIn("J. Smith", names[0])


sys.path.insert(0, str(SCRIPT.parent.parent.parent / "draw-figure" / "scripts"))
import drawio  # noqa: E402


def figure_svg(legend=True, letters=False, name="One"):
    """A rendered .drawio.svg with its diagram embedded: two parts, lettered when asked, and a legend when asked."""
    from xml.sax.saxutils import escape
    d = drawio.Doc("t", 400, 300, letters=letters)
    d.part(30, 40, 150, 70, "A", name)
    d.part(220, 40, 150, 70, "B", "Two")
    if legend:
        d.legend(20, 180, 360, [("letter:A", "A part")])
    content = escape(d.xml(), {'"': "&quot;"})
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="400" height="300" content="{content}"></svg>'


FIG_DOC = ("# Rollout: Design document\n\n" + HEADER.split("\n\n", 1)[1] + "The main point.\n\nContents:\n\n"
           "- [1 How it works](#1-how-it-works)\n\n## 1 How it works\n\n> [!IMPORTANT]\n> The takeaway.\n\n")


class FigureTests(unittest.TestCase):
    """Plan 2, task 3: the checker's figure tests (standard 5.7 and 7)."""

    def test_flags_a_png_figure(self):
        out = run_in({"doc.md": FIG_DOC + "### Figure 1: The point\n\n![The point](fig.png)\n", "fig.png": ""}, "doc.md")
        self.assertTrue(any("fig.png" in h and ".drawio.svg" in h for h in hits(out, "figure")), out)

    def test_flags_a_figure_that_fails_the_drawing_helper(self):
        out = run_in({"doc.md": FIG_DOC + "### Figure 1: The point\n\n![The point](fig.drawio.svg)\n",
                      "fig.drawio.svg": figure_svg(legend=False)}, "doc.md")
        self.assertTrue(any("legend" in h for h in hits(out, "figure")), out)

    def test_a_figure_that_meets_the_bar_passes(self):
        out = run_in({"doc.md": FIG_DOC + "### Figure 1: The point\n\n![The point](fig.drawio.svg)\n",
                      "fig.drawio.svg": figure_svg()}, "doc.md")
        self.assertEqual([], hits(out, "figure"), out)

    def test_flags_a_figure_heading_at_the_wrong_level(self):
        out = run_in({"doc.md": FIG_DOC + "#### Figure 1: The point\n\n![The point](fig.drawio.svg)\n",
                      "fig.drawio.svg": figure_svg()}, "doc.md")
        self.assertTrue(any("level" in h for h in hits(out, "figure")), out)

    def test_flags_an_image_with_no_figure_heading(self):
        out = run_in({"doc.md": FIG_DOC + "Figure 1: The point\n\n![The point](fig.drawio.svg)\n",
                      "fig.drawio.svg": figure_svg()}, "doc.md")
        self.assertTrue(any("heading" in h for h in hits(out, "figure")), out)

    def test_flags_an_image_with_no_alt_text(self):
        out = run_in({"doc.md": FIG_DOC + "### Figure 1: The point\n\n![](fig.drawio.svg)\n",
                      "fig.drawio.svg": figure_svg()}, "doc.md")
        self.assertTrue(any("alt text" in h for h in hits(out, "figure")), out)

    def test_flags_more_than_5_notes_under_a_figure(self):
        notes = "".join(f"- Note {i}.\n" for i in range(6))
        out = run_in({"doc.md": FIG_DOC + "### Figure 1: The point\n\n![The point](fig.drawio.svg)\n\n" + notes,
                      "fig.drawio.svg": figure_svg()}, "doc.md")
        self.assertTrue(any("6 notes" in h for h in hits(out, "figure")), out)

    def test_a_lead_figure_under_the_title_is_not_a_body_section(self):
        doc = ("# Rollout: Design document\n\n" + HEADER.split("\n\n", 1)[1] + "The main point.\n\n"
               "## Figure 1: The point\n\n![The point](fig.drawio.svg)\n\nContents:\n\n"
               "- [1 How it works](#1-how-it-works)\n\n## 1 How it works\n\n> [!IMPORTANT]\n> The takeaway.\n")
        out = run_in({"doc.md": doc, "fig.drawio.svg": figure_svg()}, "doc.md")
        self.assertEqual([], hits(out, "number") + hits(out, "contents") + hits(out, "figure"), out)

    def test_flags_a_typed_document_with_no_lead_figure(self):
        out = run_in({"doc.md": FIG_DOC + "Text only.\n"}, "doc.md")
        self.assertTrue(any("lead figure" in h for h in hits(out, "figure")), out)

    def test_a_type_whose_figure_is_optional_needs_no_lead_figure(self):
        for name in ("Handoff", "Merge doc", "PRD"):
            with self.subTest(type=name):
                doc = FIG_DOC.replace(": Design document", f": {name}") + "Text only.\n"
                self.assertEqual([], hits(run_in({"doc.md": doc}, "doc.md"), "figure"))

    def test_a_small_plan_can_have_a_numbered_list_in_place_of_a_figure(self):
        plan = FIG_DOC.replace(": Design document", ": Plan")
        self.assertEqual([], hits(run_in({"doc.md": plan + "1. The schema.\n2. The export.\n"}, "doc.md"), "figure"))
        late = "Text.\n\n## 1 Order\n\nText.\n\n## 2 Rollback\n\n1. Stop.\n2. Restore.\n"
        for body in ("Text only.\n", "```\n1. Not a step.\n```\n", late):
            with self.subTest(body=body):
                self.assertTrue(any("lead figure" in h for h in hits(run_in({"doc.md": plan + body}, "doc.md"), "figure")))

    def test_a_reference_guide_needs_no_lead_figure(self):
        doc = FIG_DOC.replace(": Design document", ": Reference guide") + "Text only.\n"
        self.assertEqual([], hits(run_in({"doc.md": doc}, "doc.md"), "figure"))


class FigureLetterTests(unittest.TestCase):
    """Standard 6.5: a figure has letters only when the text uses them, and the text uses only letters that it has."""

    def found(self, text, letters, name="One", alt="The point"):
        doc = FIG_DOC + f"### Figure 1: The point\n\n![{alt}](fig.drawio.svg)\n\n{text}\n"
        out = run_in({"doc.md": doc, "fig.drawio.svg": figure_svg(letters=letters, name=name)}, "doc.md")
        return hits(out, "figure")

    def test_flags_letters_that_the_text_does_not_use(self):
        for text in ("A pull request starts it.", "Run `B (2)` first.", "```\nB sends 2\n```", "Phase C starts.",
                     "## Appendix B\n\nText.", "The A/B test ran.", "[It](https://x.org/B/)", "~~~\nB sends 2\n~~~"):
            with self.subTest(text=text):
                self.assertTrue(any("letters" in h for h in self.found(text, True)))
        self.assertTrue(any("letters" in h for h in self.found("Nothing.", True, alt="The queue (B) waits")))

    def test_a_text_that_uses_one_letter_keeps_them_all(self):
        for text in ("The queue (B) waits.", "- B sends 2 to A.", "B (2) fails.", "It stops at (A).", "See A (1).",
                     "| Part | Job |\n|---|---|\n| A. You | Asks |", "Send it to A and wait.", "A sends 2 to the queue."):
            with self.subTest(text=text):
                self.assertEqual([], self.found(text, True))

    def test_flags_a_letter_in_the_text_that_no_figure_has(self):
        for text, letters in (("The queue (B) waits.", False), ("The queue (B, 2) waits.", False),
                              ("B (2) fails.", False), ("A (1) calls E (2).", True),
                              ("B sends 2 to C.", False), ("B sends 2 to D.", True), ("See (A and B).", False),
                              ("| Part | Job |\n|---|---|\n| D. Queue | Waits |", False)):
            with self.subTest(text=text):
                self.assertTrue(any("no figure" in h for h in self.found(text, letters)))
        self.assertEqual([], self.found("Choose the queue (B).", False, name="Option B"))
        self.assertTrue(self.found("The caller (A) waits.", False, name="A step"))
        for text in ("Store it in the bucket (S3).", "Choose option (A) or option (B).", "Either (A) pay, or (B) wait.",
                     "Responsible (R), accountable (A).", "Heat in celsius (C)."):
            with self.subTest(text=text):
                self.assertEqual([], self.found(text, False))

    def test_a_page_names_its_parts_with_a_suffix(self):
        page = "# Parts\n\nThe parts.\n\n![The parts](fig.drawio.svg)\n\n| Part | Job |\n|---|---|\n| C1. Hook | Starts |\n"
        with tempfile.TemporaryDirectory() as d:
            (pathlib.Path(d) / "p.md").write_text(page)
            (pathlib.Path(d) / "fig.drawio.svg").write_text(figure_svg())
            out = subprocess.run([sys.executable, str(SCRIPT), "--page", "Containers page", str(pathlib.Path(d) / "p.md")],
                                 capture_output=True, text=True, env=isolated_env(d)).stdout
        self.assertTrue(any("part C1" in h for h in hits(out, "figure")), out)

    def test_a_document_in_several_files_shares_its_letters(self):
        fig = "### Figure 1: The point\n\n![The point]({}.drawio.svg)\n\n{}\n"
        for cited, faults in (("The queue (B) waits.", 0), ("The queue waits.", 1)):
            with self.subTest(cited=cited), tempfile.TemporaryDirectory() as d:
                d = pathlib.Path(d)
                (d / "a.md").write_text(FIG_DOC + fig.format("one", "Text."))
                (d / "b.md").write_text("# More\n\n" + fig.format("two", cited))
                (d / "one.drawio.svg").write_text(figure_svg(letters=True))
                (d / "two.drawio.svg").write_text(figure_svg())
                out = subprocess.run([sys.executable, str(SCRIPT), "--document", str(d / "a.md"), str(d / "b.md")],
                                     capture_output=True, text=True, env=isolated_env(d)).stdout
                self.assertEqual(faults, len([h for h in hits(out, "figure") if "letter" in h]), out)


class CommandInTableTests(unittest.TestCase):
    """Standard 5.5: a command goes in a code block, never in a table."""

    def found(self, cells, before=""):
        """The code spans that the checker names, from one table with a row for each cell."""
        rows = "".join(f"{before}| One | {cell} |\n" for cell in cells)
        out = hits(run(f"{before}| Agent | Do this |\n{before}|---|---|\n{rows}"), "command")
        return [re.search(r"`(.*)`", h).group(1) for h in out]

    def test_flags_a_command_in_a_cell(self):
        commands = ["git clone <url>", "$ npm test", "python3 -m unittest", "claude plugin install x@y", "brew install jq",
                        "sh tools/run.sh", "scan_check.py --publish", "/plugin install x", "DEBUG=1 npm start",
                        "./run.sh --all", "cat a \\| grep b",
                    "python3 <script> <file>", "./run.sh", "pytest tests/", "backlog task list", "docker image ls", "source .venv/bin/activate"]
        self.assertEqual(commands, self.found([f"Run `{c}` first" for c in commands]))
        for before in ("   ", "> "):
            self.assertEqual(["git push"], self.found(["`git push`"], before=before))

    def test_passes_a_name_a_path_a_flag_and_a_value(self):
        names = ["git", "--publish", "docs/guide.md", "write-doc", "python 3.9", "/hooks", "check()", "<file>", "a - b",
                     "Owner: name", "true", "path with space/file.md", "make sure that",
                 "python >=3.9", "pip == 24", "-f png -e -s 2", "go to page", "source of truth", "git repository",
                 "docker image", "./docs/guide.md"]
        self.assertEqual([], self.found([f"`{n}`" for n in names]))

    def test_passes_a_command_in_a_sentence_or_a_code_block(self):
        self.assertEqual([], hits(run("Run `git push` first.\n\n```\n| `git push` |\n```\n\n~~~\n| `git push` |\n~~~\n"),
                                  "command"))


class TaskIdTest(unittest.TestCase):
    """Plan 3, task 2: a task ID from the settings file's patterns is flagged in a page that a person reads."""

    SETTINGS = "## Task ID patterns\n\n```text\n\\bCARD-\\d+(\\.\\d+)*\\b\n```\n"

    def settings_home(self, d):
        home = pathlib.Path(d) / "home"
        (home / ".config" / "reader-first").mkdir(parents=True)
        (home / ".config" / "reader-first" / "ways-of-working.md").write_text(self.SETTINGS)
        return home

    def test_flags_a_task_id_from_the_settings_file(self):
        with tempfile.TemporaryDirectory() as d:
            out = run_in({"doc.md": HEADER + "The card CARD-6.2 waits.\n"}, "doc.md", home=self.settings_home(d))
        self.assertTrue(any("CARD-6.2" in h for h in hits(out, "task ID")), out)

    def test_skips_a_fenced_code_block(self):
        with tempfile.TemporaryDirectory() as d:
            out = run_in({"doc.md": HEADER + "```\nCARD-6.2\n```\n"}, "doc.md", home=self.settings_home(d))
        self.assertEqual([], hits(out, "task ID"), out)

    def test_a_project_file_with_no_patterns_leaves_the_users_in_force(self):
        with tempfile.TemporaryDirectory() as d:
            home, doc = self.settings_home(d), pathlib.Path(d) / "work" / "doc.md"
            for settings, flagged in (("## Questions\n\nOne at a time.\n", "CARD-6.2"),
                                      (self.SETTINGS.replace("CARD", "ITEM"), "ITEM-3")):
                with self.subTest(flagged=flagged):
                    (doc.parent / ".reader-first").mkdir(parents=True, exist_ok=True)
                    (doc.parent / ".reader-first" / "ways-of-working.md").write_text(settings)
                    doc.write_text(HEADER + "The card CARD-6.2 waits, and so does ITEM-3.\n")
                    env = {k: v for k, v in os.environ.items() if k != "XDG_CONFIG_HOME"} | {"HOME": str(home)}
                    out = subprocess.run([sys.executable, str(SCRIPT), str(doc)], env=env, capture_output=True, text=True).stdout
                    self.assertEqual(1, len(hits(out, "task ID")), out)
                    self.assertIn(flagged, hits(out, "task ID")[0])

    def test_flags_nothing_with_no_settings_file(self):
        out = run_in({"doc.md": HEADER + "The card CARD-6.2 waits.\n"}, "doc.md")
        self.assertEqual([], hits(out, "task ID"), out)


class UnlinkedCountTest(unittest.TestCase):
    """Standard 6.1 and 9.2: in a research document with an Evidence entry, each sentence that states a count links it."""

    EV = "([EV-01](#ev-01-set-comparison))"

    def found(self, main="The lists differ.", heading="The lists differ", conf="HIGH: two sources agree.", bullet="One fact.",
              entry="### EV-01. Set comparison"):
        doc = HEADER + "\n\n".join([
            main, "| Finding | Confidence | Why |\n|---|---|---|\n| F1. Four names differ | HIGH | 6 names |", "Contents:",
            "- [1 Findings](#1-findings)", "## 1 Findings", f"### F1. {heading}", conf, "Why it matters: a pin fails.",
            f"- {bullet}", "## Appendix: evidence for each finding", entry, "- Result: 162 tags and 163 releases.",
            "## References", ""])
        return [h.strip() for h in hits(run_in({"doc.md": doc}, "doc.md"), "count")]

    def test_flags_each_sentence_that_the_gate_runs_left_unlinked(self):
        for text in ("159 of 163 versions have a tag. Four versions have none " + self.EV + ".",
                     "They differ on 6 " + self.EV + ". All 6 date from 2011 to 2013.",
                     "The lists disagree only on six versions."):
            with self.subTest(text=text):
                self.assertEqual(1, len(self.found(main=text)), self.found(main=text))
                self.assertEqual(1, len(self.found(bullet=text)))

    def test_passes_a_sentence_that_links_its_entry(self):
        self.assertEqual([], self.found(main=f"159 of 163 versions have a tag {self.EV}. Six names differ {self.EV}."))

    def test_versions_dates_code_and_link_text_are_no_counts(self):
        for text in ("Up to 2.34.2, v0.10.5 was tagged on 2013-08-01, and read at 11:53 UTC.", "It dates from May 2017.",
                     "The commit of 14 May 2026 sets `__version__ = 12`.", "Python Enhancement Proposal (PEP) 440 says so.",
                     "[Page 12 of the log](https://example.com) says so.", "See F2 and section 3 of the guide.",
                     "A tool finds a tag for each 2.x release.", "The API returns 404 for it.", "Two questions stay open."):
            with self.subTest(text=text):
                self.assertEqual([], self.found(main=text), self.found(main=text))

    def test_a_count_in_a_heading_needs_the_entry_in_its_finding(self):
        self.assertEqual(1, len(self.found(heading="Four versions have no tag")))
        self.assertEqual([], self.found(heading="Four versions have no tag", conf=f"HIGH: two sources agree {self.EV}."))
        self.assertEqual([], self.found(heading="Version 2.0.0 is tagged"))

    def test_a_document_with_no_evidence_entry_is_not_tested(self):
        self.assertEqual([], self.found(main="The lists differ on 6 names.", entry="### F1 evidence"))


class FileSizeTest(unittest.TestCase):
    """VS Code's Markdown Editor opens a file over 65,536 bytes as raw text, so its figures do not show."""

    @staticmethod
    def of_size(size, fill="a"):
        body = HEADER + "Text.\n\n```\n"
        end = "\n```\n"
        left = size - len((body + end).encode())
        return body + fill * (left // len(fill.encode())) + "a" * (left % len(fill.encode())) + end

    def test_flags_a_file_over_60_kib_with_its_name_and_size(self):
        out = run_in({"doc.md": self.of_size(62 * 1024)}, "doc.md")
        found = hits(out, "size")
        self.assertEqual(1, len(found), out[:300])
        self.assertIn("doc.md", found[0])
        self.assertIn("63,488 bytes", found[0])

    def test_passes_a_file_of_60_kib(self):
        out = run_in({"doc.md": self.of_size(60 * 1024)}, "doc.md")
        self.assertEqual([], hits(out, "size"))

    def test_the_size_it_prints_is_over_the_limit_that_it_names(self):
        out = run_in({"doc.md": self.of_size(60 * 1024 + 1)}, "doc.md")
        self.assertIn("61,441 bytes", hits(out, "size")[0])

    def test_counts_bytes_and_not_characters(self):
        out = run_in({"doc.md": self.of_size(61 * 1024 + 3, fill="\u2192")}, "doc.md")
        self.assertEqual(1, len(hits(out, "size")))


if __name__ == "__main__":
    unittest.main()
