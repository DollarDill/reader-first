"""Tests for scan_check.py: the spelling check and the repeated-fault checks.

Run: python3 -m unittest discover -s <skill>/scripts
"""
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).with_name("scan_check.py")

HEADER = "# Title\n\nProject: rollout | Owner: D. Frawley | Date: 2026-11-16 | Review by: 2027-02-16 | Status: DRAFT | Reader: the approver\n\n"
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


JAMS_PAGE = """Most of the jams are at Orrin.

## Figure 1: Orrin jams most

![Orrin jams most](a.drawio.svg)

| What we found | Source |
|---|---|
| Orrin had 23 jams | [The log](log.csv) |
| Open: what causes them? | Open one machine |
"""


class ResearchPage(unittest.TestCase):
    """The owner's yes of 2027-01-01: one page with an answer, a picture and a table. The proof is a file for agents."""

    def scan(self, body=JAMS_PAGE, proof="x.proof.md", *flags):
        files = {"x.md": HEADER.replace("# Title", "# Jams: Research document") + body, "log.csv": "1\n"}
        if proof:
            files[proof] = HEADER + "## Findings\n\n" + "\n".join(GOOD_FINDING)
        return run_in(files, *flags, "x.md")

    def test_a_page_of_the_form_passes_with_no_contents_callout_or_references(self):
        out = self.scan()
        for name in ("research", "references", "contents", "number", "takeaway", "project"):
            self.assertEqual([], hits(out, name), out)

    def test_each_finding_links_its_source(self):
        out = self.scan(JAMS_PAGE.replace("[The log](log.csv)", "The log"))
        self.assertIn("links no source", hits(out, "research")[0])

    def test_an_open_row_says_what_settles_it(self):
        out = self.scan(JAMS_PAGE.replace("Open one machine", ""))
        self.assertIn("what settles it", hits(out, "research")[0])

    def test_a_page_with_no_table_a_section_or_no_proof_is_a_fault(self):
        self.assertIn("no table of findings", "".join(hits(self.scan("The answer.\n"), "research")))
        self.assertIn("proof file", "".join(hits(self.scan(JAMS_PAGE + "\n## 2 Gaps\n\nNone.\n"), "research")))
        self.assertIn("x.proof.md", "".join(hits(self.scan(proof=None), "research")))

    def test_over_seven_findings_split_the_question(self):
        rows = "| Orrin had 23 jams | [The log](log.csv) |\n"
        self.assertIn("over 7", "".join(hits(self.scan(JAMS_PAGE.replace(rows, rows * 8)), "research")))

    def test_an_open_row_does_not_count_and_the_owner_is_a_source(self):
        row = "| Orrin had 23 jams | [The log](log.csv) |\n"
        self.assertEqual([], hits(self.scan(JAMS_PAGE.replace(row, row * 7)), "research"))
        self.assertEqual([], hits(self.scan(JAMS_PAGE.replace("[The log](log.csv)", "(owner, 2026-12-30)")), "research"))

    def test_what_the_page_leaves_out_is_a_fault_at_any_level(self):
        for extra, words in (("\n### Gaps\n\nNone.\n", "proof file"), ("\n> [!IMPORTANT]\n> Look.\n", "callout"),
                             ("\n![Again](a.drawio.svg)\n", "2 figures")):
            self.assertIn(words, "".join(hits(self.scan(JAMS_PAGE + extra), "research")), extra)
        self.assertEqual([], hits(self.scan(JAMS_PAGE + "\n```text\n## no heading\n```\n"), "research"))

    def test_a_near_miss_in_the_last_header_still_tests_the_rows(self):
        out = self.scan(JAMS_PAGE.replace("| Source |", "| **Sources** |").replace("[The log](log.csv)", "The log"))
        self.assertIn("links no source", "".join(hits(out, "research")))

    def test_an_empty_proof_and_the_older_form_are_named(self):
        files = {"x.md": HEADER.replace("# Title", "# Jams: Research document") + JAMS_PAGE, "x.proof.md": "", "log.csv": "1\n"}
        self.assertIn("no findings", "".join(hits(run_in(files, "x.md"), "research")))
        old = run("## 1 Findings\n\n### F1. It holds\n", header=HEADER.replace("# Title", "# A: Research document"))
        self.assertIn("older form", "".join(hits(old, "research")))

    def review(self, name, files, *flags):
        with tempfile.TemporaryDirectory() as d:
            for file, text in files.items():
                (pathlib.Path(d) / file).write_text(text)
            return subprocess.run([sys.executable, str(SCRIPT), "--review", "--type", "Research document", *flags,
                                   str(pathlib.Path(d) / name)], capture_output=True, text=True, env=isolated_env(d))

    def test_the_review_asks_for_no_figure_in_the_proof_file(self):
        done = self.review("x.proof.md", {"x.proof.md": HEADER + "## Findings\n\n" + "\n".join(GOOD_FINDING)})
        self.assertEqual(0, done.returncode, done.stdout)

    def test_the_named_type_holds_when_the_title_names_none(self):
        self.assertIn("x.proof.md", "".join(hits(self.review("x.md", {"x.md": HEADER + JAMS_PAGE}).stdout, "research")))

    def test_a_flagged_cause_says_that_another_word_is_no_fix(self):
        out = self.review("x.md", {"x.md": HEADER + "The row is wet because the fishmonger hoses down.\n"}).stdout
        self.assertIn("is no fix", "".join(hits(out, "cause")))

    def test_a_row_with_a_source_is_sourced(self):
        text = HEADER + JAMS_PAGE.replace("Orrin had 23 jams |", "Orrin had 23 jams. That is 50% of all |")
        self.assertEqual([], hits(self.review("x.md", {"x.md": text}).stdout, "claim"))

    def test_the_proof_file_keeps_the_count_and_the_advice_checks(self):
        text = (HEADER + "## Findings\n\n" + "\n".join(GOOD_FINDING) + "\n## Implications\n\n- We recommend 14 of them.\n\n"
                "## Appendix\n\n### EV-01. The count\n\n14.\n")
        out = run_in({"x.proof.md": text}, "x.proof.md")
        self.assertTrue(hits(out, "count"), out)
        self.assertIn("in Implications", "".join(hits(out, "research")))

    def test_the_proof_file_needs_no_contents_callout_or_table(self):
        out = run_in({"x.proof.md": HEADER + "## Findings\n\n" + "\n".join(GOOD_FINDING)}, "x.proof.md")
        for name in ("research", "contents", "number", "takeaway"):
            self.assertEqual([], hits(out, name), out)
        bad = run_in({"x.proof.md": HEADER + "## Findings\n\n### F1. It holds\n\nIt is old.\n"}, "x.proof.md")
        self.assertIn("no HIGH, MEDIUM or LOW confidence", bad)


class ProjectInTheHeaderLine(unittest.TestCase):
    """The owner, 2027-01-01: "make the project name in all docs metadata from now on"."""

    def test_a_header_line_names_the_project_first(self):
        self.assertEqual([], hits(run("Text.\n"), "project"))
        for header in ("Owner: D | Date: 2027-01-01", "Owner: D | Project: x", "Project: <name> | Owner: D", "Project:  | Owner: D"):
            with self.subTest(header=header):
                self.assertTrue(hits(run("Text.\n", header=f"# Title\n\n{header} | Status: DRAFT\n\n"), "project"))

    def test_a_typed_document_with_no_header_line_is_a_fault_and_a_merge_doc_is_not(self):
        self.assertTrue(hits(run("Text.\n", header="# A: Plan\n\n"), "project"))
        for header in ("# A: Merge doc\n\n", "# Notes\n\n", "# A: Merge doc\n\nOwner: D | Status: DRAFT\n\n"):
            self.assertEqual([], hits(run("Text.\n", header=header), "project"))

    def test_a_review_does_not_end_while_the_header_line_lacks_the_project(self):
        for owner, code in (("Owner: D", 3), ("Date: 2027-01-01 | Owner: D", 3), ("**Owner:** D | **Date:** 2027", 3), ("**Owner**: D | Date: 2027", 3),
                            ("Review by: Fri | Owner: D", 3), ("Date: 2027-01-01 | Reader: the owner", 3),
                            ("Project: x | Date: 2027-01-01", 0), ("**Project:** x | **Owner:** D", 0), ("**Project**: x | Owner: D", 0),
                            ("Project: x | Date: 2027 | Owner: D", 0), ("Project: x | Owner: D", 0)):
            with tempfile.TemporaryDirectory() as d:
                doc = pathlib.Path(d) / "doc.md"
                doc.write_text(f"# A: Handoff\n\n{owner} | Status: DRAFT\n\nText.\n")
                done = subprocess.run([sys.executable, str(SCRIPT), "--review", "--type", "Handoff", str(doc)], capture_output=True,
                                      text=True, env=isolated_env(d))
            self.assertEqual(code, done.returncode, done.stdout)

    def test_a_line_of_links_and_a_table_are_no_header_line(self):
        with tempfile.TemporaryDirectory() as d:
            doc = pathlib.Path(d) / "README.md"
            doc.write_text("# A\n\nStatus: beta | [Docs](README.md)\n\n| Step | Owner: |\n|---|---|\n| One | D |\n")
            out = subprocess.run([sys.executable, str(SCRIPT), "--page", "README", str(doc)], capture_output=True, text=True,
                                 env=isolated_env(d)).stdout
        self.assertNotIn("an owner line", out)

    def test_a_proof_file_has_a_header_line(self):
        self.assertTrue(hits(run_in({"x.proof.md": "# A\n\n## Findings\n"}, "x.proof.md"), "project"))

    def test_the_header_line_is_no_prose_with_the_project_in_it(self):
        out = run("Text.\n", header="# A: Plan\n\nProject: x | Owner: J. Smith | Status: DRAFT\n\n")
        self.assertEqual([], hits(out, "name"))
        self.assertIn("length: 1 words", out)


class NoReferencesMode(unittest.TestCase):
    def run_document(self, *flags):
        with tempfile.TemporaryDirectory() as d:
            a, b = pathlib.Path(d) / "a.md", pathlib.Path(d) / "b.md"
            a.write_text("# Part A\n\nContents: [1 Start](#1-start)\n\n## 1 Start\n\n"
                         "> [!IMPORTANT]\n> Point A.\n\nSee [part B](b.md).\n")
            b.write_text("# Part B\n\nContents: [1 Finish](#1-finish)\n\n## 1 Finish\n\n"
                         "> [!IMPORTANT]\n> Point B.\n\nSee [part A](a.md).\n")
            out = subprocess.run([sys.executable, str(SCRIPT), *flags, str(a), str(b)],
                                 capture_output=True, text=True, env=isolated_env(d))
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
                                 capture_output=True, text=True, env=isolated_env(d)).stdout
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
    """Standard 9: each type's length limit counts the words before the Appendix."""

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
        self.assertEqual(limits["research document"], ("Research document", [400]))
        self.assertEqual(limits["design document"], ("Design document", [750, 5000]))
        self.assertEqual(limits["prd"], ("PRD", [750]))
        self.assertEqual(limits["brd"], ("BRD", [1000]))
        self.assertEqual(limits["knowledge-sharing explainer"], ("Knowledge-sharing explainer", [1000]))
        self.assertEqual(limits["reference guide"], ("Reference guide", []))
        self.assertEqual(len(limits), 18, sorted(limits))

    def test_document_mode_counts_the_parts_together(self):
        with tempfile.TemporaryDirectory() as d:
            a, b, c = (pathlib.Path(d) / n for n in ("a.md", "b.md", "c.md"))
            a.write_text("# Rollout plan: Decision doc\n\n" + " ".join(["word"] * 350) + "\n")
            b.write_text("# Part two\n\n" + " ".join(["word"] * 350) + "\n\n## Appendix\n\n" + "extra " * 50 + "\n")
            c.write_text("# Part three\n\n" + " ".join(["extra"] * 400) + "\n")
            out = subprocess.run([sys.executable, str(SCRIPT), "--document", "--no-references", str(a), str(b), str(c)],
                                 capture_output=True, text=True, env=isolated_env(d)).stdout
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


STYLE = ("size", "length", "page", "takeaway", "number", "contents", "bold", "word", "voice", "pronoun", "name", "spelling",
         "acronym", "research", "command", "figure", "list", "project")
FIXED = ("references", "cite", "code", "count", "local", "task ID", "claim", "cause", "type")
EVERY_FAULT = HEADER.replace("Project: rollout | ", "") + """## Body

The colour should hold. It stays because he asked J. Smith about the QXZ. See section 4, AB-12 and [a page](gone.md).

**Start** in bold.

![A view](view.png)

| Step | Do |
|---|---|
| One | `npm install left-pad` |

""" + "- item\n" * 8 + """
## 1 Findings

### F1. It holds

We counted 14 of them, or 50% of all.

## Appendix

### EV-01 The count

14.
"""


class ChecksOff(unittest.TestCase):
    """The review of 0.7.0, 2026-12-29: British spelling was a fault after the settings asked for it."""

    def scan(self, *flags, user="", team="", text=EVERY_FAULT):
        with tempfile.TemporaryDirectory() as d:
            root = pathlib.Path(d)
            for folder, line in ((root / "home/.config/reader-first", user), (root / "work/.reader-first", team)):
                folder.mkdir(parents=True)
                if line:
                    (folder / "ways-of-working.md").write_text(f"# Ways\n\n## Settings\n\n```text\n{line}\n```\n")
            (root / "work" / "doc.md").write_text(text)
            subprocess.run(["git", "init", "-q", str(root / "work")], check=True)
            done = subprocess.run([sys.executable, str(SCRIPT), *flags, str(root / "work" / "doc.md")], capture_output=True, text=True,
                                  env=isolated_env(d, root / "home"))
            self.assertEqual("", done.stderr)
            return done.stdout.replace(d, "")

    def test_the_document_sets_off_each_check(self):
        out = self.scan("--publish", "--review")
        for name in set(STYLE + FIXED) - {"size", "page", "task ID"}:
            with self.subTest(name=name):
                self.assertTrue(hits(out, name + " ") or hits(out, name + ":"), out)

    def test_each_style_check_goes_off_by_its_name_and_no_other_line_changes(self):
        before = self.scan().splitlines()
        for name in ("spelling", "word", "figure", "length"):
            with self.subTest(name=name):
                out = self.scan(user=f"checks-off: {name}").splitlines()
                kept = [line for line in before if not re.match(rf"  {name}\b", line)]
                self.assertEqual(kept, [line for line in out if not line.startswith("  off:")])
                self.assertEqual([f"  off: {name}, in your settings"], [line for line in out if line.startswith("  off:")])

    def test_all_the_style_checks_off_leaves_the_sources_and_the_links(self):
        out = self.scan("--publish", "--review", team="checks-off: " + ", ".join(STYLE), text=EVERY_FAULT + "x " * 40_000)
        self.assertIn("broken files ['gone.md'", out)
        for name in STYLE:
            self.assertEqual([], [hit for hit in hits(out, name) if "confidence (standard" not in hit and "0 evidence" not in hit], name)
        for name in set(FIXED) - {"task ID"}:
            self.assertTrue(hits(out, name), name)
        self.assertIn("in the project's settings", out)

    def test_a_line_with_a_fixed_check_or_an_unknown_name_is_not_used(self):
        for name, why in (("cite", "cannot be turned off"), ("references", "cannot be turned off"), ("task ID", "cannot be turned off"), ("speling", "no check is named")):
            with self.subTest(name=name):
                out = self.scan(user=f"checks-off: spelling, {name}")
                self.assertTrue(hits(out, "spelling"), out)
                self.assertRegex(out, rf"settings: .*{why}")
                self.assertNotIn("  off:", out)
        for bad, good, where in (("user", "team", "the project's"), ("team", "user", "your")):
            with self.subTest(bad=bad):
                out = self.scan(**{bad: "checks-off: word, cite", good: "checks-off: spelling"})
                self.assertRegex(out, "settings: .*so this line is not used")
                self.assertIn(f"  off: spelling, in {where} settings", out)
                self.assertTrue(hits(out, "word") and not hits(out, "spelling"), out)

    def test_a_setting_that_is_not_read_says_so(self):
        """Review of 2026-12-29: each of these left spelling on, and said nothing."""
        good = "## Settings\n\n```text\nchecks-off: spelling\n```\n"
        cases = {"a wrong key": (good.replace("checks-off", "check-off"), "no setting is named"),
                 "a credential": (good + "\npass" + "word: hunter2abcdef\n", "looks like a credential"),
                 "no heading": ("checks-off: spelling\n", "not in the first code block under"),
                 "a list item": ("## Settings\n\n- checks-off: spelling\n", "not in the first code block under"),
                 "a second block": ("## Settings\n\n```text\nmerge: local\n```\n\n```text\nchecks-off: spelling\n```\n", "not in the first code block under"),
                 "no code block": ("## Settings\n\nchecks-off: spelling\n", "not in the first code block under"),
                 "a link": (None, "is a symbolic link")}
        for name, (text, why) in cases.items():
            with self.subTest(case=name), tempfile.TemporaryDirectory() as d:
                folder = pathlib.Path(d) / "home/.config/reader-first"
                folder.mkdir(parents=True)
                if text is None:
                    (pathlib.Path(d) / "dotfile.md").write_text(good)
                    (folder / "ways-of-working.md").symlink_to(pathlib.Path(d) / "dotfile.md")
                else:
                    (folder / "ways-of-working.md").write_text(text)
                out = run_in({"doc.md": HEADER + "The colour holds.\n"}, "doc.md", home=pathlib.Path(d) / "home")
                self.assertTrue(hits(out, "spelling"), out)
                self.assertRegex(out, f"settings: .*{why}")
        with tempfile.TemporaryDirectory() as d:
            folder = pathlib.Path(d) / "home/.config/reader-first"
            folder.mkdir(parents=True)
            (folder / "ways-of-working.md").write_text("## Settings\n\n```text\nmerge: gitlab\n```\n")
            self.assertEqual([], hits(run_in({"doc.md": HEADER}, "doc.md", home=pathlib.Path(d) / "home"), "settings"), "another setting's fault is not the checker's")

    def test_an_empty_value_is_no_line_and_two_lines_add_up(self):
        """Round 2, 2026-12-29."""
        out = self.scan(user="checks-off:\nmerge: local")
        self.assertTrue(hits(out, "spelling"))
        self.assertEqual([], hits(out, "settings") + hits(out, "off:"), out)
        self.assertIn("  off: spelling, word, in your settings", self.scan(user="checks-off: spelling\nchecks-off: word"))

    def test_none_gives_way_to_a_later_line_and_a_later_none_clears(self):
        self.assertIn("  off: spelling, in your settings", self.scan(user="checks-off: none\nchecks-off: spelling"))
        out = self.scan(user="checks-off: spelling\nchecks-off: none")
        self.assertTrue(hits(out, "spelling") and not hits(out, "settings") and not hits(out, "off:"), out)

    def test_a_second_line_outside_the_block_says_so(self):
        """Round 4, 2026-12-30: the line in the block was used, and the other one was dropped with no word."""
        block = "```text\nchecks-off: {}\n```\n"
        for text, off in (("## Settings\n\n" + block.format("spelling") + "\n" + block.format("word"), "spelling"),
                          ("## Settings\n\n" + block.format("spelling") + "\n## Settings\n\n" + block.format("word"), "word")):
            with self.subTest(off=off), tempfile.TemporaryDirectory() as d:
                folder = pathlib.Path(d) / "home/.config/reader-first"
                folder.mkdir(parents=True)
                (folder / "ways-of-working.md").write_text(text)
                out = run_in({"doc.md": HEADER}, "doc.md", home=pathlib.Path(d) / "home")
                self.assertIn(f"  off: {off}, in your settings", out)
                self.assertRegex(out, "settings: .*not in the first code block under")

    def test_a_flood_of_bad_lines_is_cut(self):
        out = self.scan(team="\n".join(f"key{n}: x" for n in range(200)))
        self.assertLessEqual(len(hits(out, "settings")), 11)
        self.assertTrue(hits(out, "settings: and 190 more"), out[:900])

    def test_a_finding_with_no_confidence_or_evidence_shows_with_the_research_form_off(self):
        text = HEADER + "## 1 Findings\n\n### F1. The cache is safe to remove\n\nIt is old.\n"
        out = self.scan(team="checks-off: research", text=text)
        self.assertEqual(2, len(hits(out, "research")), out)
        self.assertIn("no HIGH, MEDIUM or LOW confidence", out)
        self.assertIn("0 evidence bullets", out)

    def test_the_teams_line_wins_and_none_turns_every_check_on(self):
        out = self.scan(user="checks-off: spelling", team="checks-off: word")
        self.assertTrue(hits(out, "spelling") and not hits(out, "word"), out)
        self.assertTrue(hits(self.scan(user="checks-off: spelling", team="checks-off: none"), "spelling"))

    def test_a_page_and_a_document_in_parts_follow_the_settings(self):
        self.assertTrue(hits(self.scan("--page", "How-to guide"), "page"))
        self.assertEqual([], hits(self.scan("--page", "How-to guide", user="checks-off: page"), "page"))
        self.assertTrue(hits(self.scan("--document"), "length"))
        self.assertEqual([], hits(self.scan("--document", user="checks-off: length"), "length"))

    def test_each_name_that_the_script_reports_is_a_style_check_or_a_fixed_one(self):
        source = SCRIPT.read_text()
        self.assertEqual(set(STYLE + FIXED), set(re.findall(r'(?:report\(|line = )f?"  (task ID|[a-z]+)', source))
                         | set(re.findall(r'\("([a-z]+)", (?:RATE|CAUSE), ', source)))
        self.assertEqual([], re.findall(r'print\(f?"  (?! |first lines|next|off|settings)[a-zA-Z ]+', source))


class ReviewNext(unittest.TestCase):
    """Three of three practice agents stopped after the scan. Its last line sends them on, and names no fault."""

    def test_the_last_line_sends_the_writer_to_the_review(self):
        for flags in ((), ("--publish",), ("--document",), ("--page", "How-to guide")):
            with self.subTest(flags=flags):
                last = run("Text.\n", *flags).splitlines()[-1]
                self.assertRegex(last, "^  next: .*again with --review.*review step")

    def test_review_prints_the_whole_page_then_each_question(self):
        """In the hidden twin, none of three agents read the page after the scan. Now the scan shows it."""
        for flags in (("--review",), ("--document", "--review"), ("--page", "How-to guide", "--review")):
            with self.subTest(flags=flags):
                out = run("Put it in the amber lane.\n\nLast line.\n", *flags)
                page = out.split("== review: ")[1].split("== review questions")
                self.assertRegex(page[0], r"(?m)^ +1 # Title$")
                self.assertRegex(page[0], r"(?m)^ +5 Put it in the amber lane\.$")
                self.assertRegex(page[0], r"(?m)^ +7 Last line\.$")
                for name in ("Background", "Sources", "Why", "First screen", "Who does what", "Stuck test", "Figure"):
                    self.assertRegex(page[1], rf"(?m)^  {name}: .+ It fails when: .+\.$")
                self.assertNotIn("](", page[1])
                self.assertRegex(out, r"(?m)^  next: .*run this again")

    def test_review_keeps_all_its_output_short_enough_to_be_seen(self):
        """A harness cut 65 KB of output to a preview of 2 KB, and the page and the questions were gone."""
        long = "Put it in the amber lane.\n\n" * 800
        with tempfile.TemporaryDirectory() as d:
            files = [pathlib.Path(d) / f"{n}.md" for n in range(4)]
            for f in files:
                f.write_text(HEADER + long[:9000])
            for flags in ((), ("--document",)):
                out = subprocess.run([sys.executable, str(SCRIPT), "--review", *flags, *map(str, files)],
                                     capture_output=True, text=True, env=isolated_env(d)).stdout
                self.assertLess(len(out), 25_000)
                self.assertIn("Read the whole file now, in parts", out)
                self.assertIn("  Stuck test: ", out)

    def test_review_works_with_no_utf8_locale(self):
        with tempfile.TemporaryDirectory() as d:
            doc = pathlib.Path(d) / "doc.md"
            doc.write_text("# Title\n\nText.\n")
            env = {**isolated_env(d), "LC_ALL": "C", "PYTHONUTF8": "0", "PYTHONCOERCECLOCALE": "0"}
            done = subprocess.run([sys.executable, str(SCRIPT), "--review", str(doc)], capture_output=True, text=True, env=env)
            self.assertEqual((0, ""), (done.returncode, done.stderr))

    def test_missing_questions_are_said(self):
        with tempfile.TemporaryDirectory() as d:
            copy = pathlib.Path(d) / "writing-standard"
            shutil.copytree(SCRIPT.parents[1], copy)
            doc = pathlib.Path(d) / "doc.md"
            doc.write_text("# Title\n\nText.\n")
            out = subprocess.run([sys.executable, str(copy / "scripts/scan_check.py"), "--review", str(doc)],
                                 capture_output=True, text=True, env=isolated_env(d)).stdout
            self.assertIn("Not found. Read step 7 of the write-doc skill", out)

    def test_review_names_a_required_figure_that_is_missing(self):
        """An agent left the figure out "to keep the handout short", as its title named no type."""
        for kind in ("Knowledge-sharing explainer", "explainer", "How-to guide"):
            self.assertIn("requires one, and this page has none", run("Text.\n", "--review", "--type", kind))
        last = run("Text.\n", "--review", "--type", "Decision doc").splitlines()[-1]
        self.assertIn("NOT FINISHED", last, "three of three agents passed over it in the middle of the output")
        self.assertNotIn("requires one", run("Text.\n", "--review", "--type", "Reference guide"))
        self.assertNotIn("requires one", run("![A view](v.drawio.svg)\n", "--review", "--type", "explainer"))
        self.assertIn("  type: ", run("Text.\n", "--review"))
        self.assertNotIn("  type: ", run("Text.\n", "--review", "--type", "explainer"))

    def test_an_unknown_type_is_named(self):
        done = subprocess.run([sys.executable, str(SCRIPT), "--type", "poem", "x.md"], capture_output=True, text=True)
        self.assertEqual(2, done.returncode)
        self.assertIn("--type takes one of", done.stderr)

    def test_review_shows_the_first_use_of_each_term(self):
        """An agent told the user in the hand-over to look at "number 9", and never asked what it is."""
        body = "![Number 9](v.drawio.svg)\n\nSend them to number 9.\n\nNumber 9 is a shop.\n"
        out = run(body, "--review", "--terms", "Number 9; the dairy").split("== first uses")[1]
        self.assertIn("   7 Number 9 | Send them to number 9.", out)
        self.assertIn("   - the dairy | not in the page", out)
        self.assertNotIn("with --terms", out)
        self.assertIn("ask the owner now, even after a question that you called the last", out)
        self.assertIn("With nobody to ask, mark each gap as open in the page, and name it in the first sentence of your reply. End with one question", out)
        self.assertIn("with --terms", run(body, "--review"))

    def test_review_names_a_rate_with_no_source(self):
        def claims(line):
            return len(re.findall(r"(?m)^  claim L\d+: ", run(line + "\n", "--review")))
        for line in ("It is the cause 9 times out of 10.", "Nine out of ten fail.", "It grew 12.5% in May.", "1 in 5 is late.",
                     "It sells twice as fast.", "It is three times faster.", "It is 50 % full.", "Two times tougher than tin.",
                     "See [the map](m.md). Nine out of ten fail."):
            self.assertEqual(1, claims(line), line)
        for line in ("Do step 2 in 3 minutes.", "It is nearly always the paper.", "It grew [12% in May](x.md).",
                     "The tour is 4 in 2026.", "```\n50%\n```", "Set `width: 50%` there.",
                     "The boxes double as seats.", "Ring three times per week.", "Knock two times after dark.",
                     "Put all three in one box.", "Do step 2 in 30 seconds.", "It fails 50% of the time, says\n[the log](x.md).",
                     "It is 50% <https://a.example>.", "It is 50%.[^1]", "Sales rose 12% (owner, 2026-11-18)."):
            self.assertEqual(0, claims(line), line)

    def review(self, files, *flags, **env):
        with tempfile.TemporaryDirectory() as d:
            for name, text in files.items():
                (pathlib.Path(d) / name).write_text(text, encoding="utf-8")
            return subprocess.run([sys.executable, str(SCRIPT), "--review", *flags, *files], capture_output=True,
                                  cwd=d, env={**isolated_env(d), **env})

    def test_a_type_of_the_owners_own_still_gets_its_review(self):
        """A custom template can add a type, such as "release announcement"."""
        for kind in ("release announcement", "document", "page"):
            out = run("Text.\n", "--review", "--type", kind)
            self.assertIn("== review questions", out)
            self.assertIn(f"type: {kind!r} is not", out)
            self.assertNotIn("requires one", out)
        self.assertNotIn("is not one of the standard's", run("Text.\n", "--review", "--type", "Product requirements document (PRD)"))

    def test_a_page_with_no_required_figure_fails_the_command(self):
        """Two of three research agents read "NOT FINISHED", and handed over "one short page with a table and no diagram"."""
        flags = ("--type", "explainer")
        bare = self.review({"a.md": "# A\n"}, *flags)
        self.assertEqual(3, bare.returncode)
        self.assertIn("A table, a short page, an email or a printout is no reason", bare.stdout.decode())
        self.assertEqual(0, self.review({"a.md": "# A\n\n![Flow](a.drawio.svg)\n"}, *flags).returncode)

    def test_a_type_alone_starts_the_review(self):
        """One agent named the type and left out --review, so nothing told it that the picture was missing."""
        with tempfile.TemporaryDirectory() as d:
            (pathlib.Path(d) / "a.md").write_text("# A\n")
            run_with = lambda *flags: subprocess.run([sys.executable, str(SCRIPT), *flags, f"{d}/a.md"], capture_output=True, text=True, env=isolated_env(d))
            typed, plain = run_with("--type", "explainer"), run_with()
        self.assertEqual(3, typed.returncode)
        self.assertIn("== review questions", typed.stdout)
        self.assertEqual(0, plain.returncode, "a plain scan only reports")

    def test_a_codebase_page_with_no_lead_figure_fails_the_command(self):
        self.assertEqual(3, self.review({"README.md": "# A\n\nIt does one thing.\n\n## Use\n\nRun it.\n"}, "--page", "README").returncode)
        low = self.review({"README.md": "# A\n\nIt does one thing.\n\n## Use\n\n![A view](diagrams/v.drawio.svg)\n"}, "--page", "README")
        self.assertEqual(3, low.returncode)
        self.assertIn("Move the lead figure up when it is below. Otherwise draw it, and leave the other pictures where they are", low.stdout.decode())
        self.assertNotIn("has none", low.stdout.decode())
        self.assertEqual(0, self.review({"a.md": "# A\n\nA list.\n\n## Names\n\nOne.\n"}, "--page", "Reference guide").returncode)

    def test_each_file_keeps_its_own_settings_for_the_figure(self):
        """The settings of the last file decided for all of them."""
        off = "## Settings\n\n```text\nchecks-off: figure\n```\n"
        files = {"a.md": "# A\n", "off/.reader-first/ways-of-working.md": off, "off/c.md": "# C\n"}
        for order in (("a.md", "off/c.md"), ("off/c.md", "a.md")):
            with tempfile.TemporaryDirectory() as d:
                for name, text in files.items():
                    (pathlib.Path(d) / name).parent.mkdir(parents=True, exist_ok=True)
                    (pathlib.Path(d) / name).write_text(text)
                out = subprocess.run([sys.executable, str(SCRIPT), "--type", "explainer", *order], cwd=d, capture_output=True, text=True, env=isolated_env(d))
            self.assertEqual(3, out.returncode, order)
            self.assertIn("figure a.md: NOT FINISHED", out.stdout)
            self.assertNotIn("figure off/c.md: NOT FINISHED", out.stdout)

    def test_a_split_document_needs_one_figure(self):
        files = {"a.md": "# A\n\n![A view](v.drawio.svg)\n", "b.md": "# B\n\nNine out of ten fail.\n"}
        flags = ("--type", "Design document", "--terms", "fail")
        whole = self.review(files, *flags, "--document").stdout.decode()
        self.assertNotIn("NOT FINISHED", whole)
        self.assertIn("claim b.md L3: ", whole)
        self.assertIn("b.md 3 fail | Nine", whole)
        self.assertIn("figure b.md: NOT FINISHED", self.review(files, *flags).stdout.decode())
        self.assertIn("NOT FINISHED", self.review({"a.md": "# A\n", "b.md": "# B\n"}, *flags, "--document").stdout.decode())

    def test_a_figure_or_a_rate_that_no_reader_sees_does_not_count(self):
        for hidden in ("<!-- ![a](a.svg) 50% -->", "`![a](a.svg) 50%`", "~~~\n![a](a.svg) 50%\n~~~",
                       "- One\n\n  ```\n  ![a](a.svg) 50%\n  ```"):
            out = run(hidden + "\n", "--review", "--type", "explainer")
            self.assertIn("NOT FINISHED", out, hidden)
            self.assertNotIn("  claim L", out, hidden)

    def test_a_page_that_asks_for_one_yes_or_no_hears_what_to_draw(self):
        """None of six vote pages had a figure: a question map has nothing to show for one question."""
        words = "For one yes or no, draw the reader's steps with their dates"
        self.assertIn(words, run("# Vote\n", "--review", "--type", "decision doc"))
        self.assertNotIn(words, run("# Vote\n", "--review", "--type", "explainer"))
        self.assertIn("Never offer to leave it out", run("# Vote\n", "--review", "--type", "decision doc").splitlines()[-1], "one agent asked, and recommended no picture")

    def test_a_small_plan_takes_a_numbered_list_for_its_figure(self):
        self.assertIn("NOT FINISHED", run("Text.\n", "--review", "--type", "Plan"))
        self.assertNotIn("NOT FINISHED", run("1. Dig.\n2. Fill.\n", "--review", "--type", "Plan"))

    def test_the_first_use_is_the_one_that_the_reader_meets(self):
        for term, body, shown in (
                ("ICE", "The service starts.\n\nICE is a train.\n", "7 ICE | ICE is a train."),
                ("amber lane", "Put it in the amber\nlane.\n", "5 amber lane | Put it in the amber"),
                ("amber lane", "Two amber lanes.\n", "5 amber lane | Two amber lanes."),
                ("Dana's", "Ask at Dana\u2019s.\n", "5 Dana's | Ask at"),
                ("big bay", "The **big** bay.\n", "5 big bay | The **big** bay."),
                ("zorb", "<!-- zorb -->\n\nA zorb.\n", "7 zorb | A zorb."),
                ("a.*b(", "Use a.*b( here.\n", "5 a.*b( | Use a.*b( here.")):
            self.assertIn(shown, run(body, "--review", "--terms", term).split("== first uses")[1], term)
        late = run("word " * 200 + "zorb end.\n", "--review", "--terms", "zorb").split("== first uses")[1]
        self.assertIn("zorb end.", late)

    def test_review_counts_the_terms_and_the_claims_in_its_length(self):
        body = "Nine out of ten fail.\n\n" * 600
        terms = "; ".join(f"term {n}" for n in range(40))
        out = run(body, "--review", "--type", "explainer", "--terms", terms)
        self.assertLess(len(out), 25_000)
        self.assertIn("more like these", out)
        self.assertIn("NOT FINISHED", out.splitlines()[-1])
        near = run(("The " + "zorb " * 60 + "\n\n") * 50, "--review", "--terms", "; ".join(["zorb"] * 40))
        self.assertLess(len(near), 25_000)

    def test_review_prints_a_page_that_the_locale_cannot_hold(self):
        done = self.review({"d.md": "# T\n\nA \u2192 b\n"}, PYTHONIOENCODING="latin-1")
        self.assertEqual((0, b""), (done.returncode, done.stderr))

    def test_a_missing_value_is_said(self):
        for flags in (("--review", "--terms", "d.md"), ("--review", "--terms"), ("--terms", "--type", "explainer", "d.md"),
                      ("--review", "--type", "d.md")):
            done = subprocess.run([sys.executable, str(SCRIPT), *flags], capture_output=True, text=True)
            self.assertEqual(2, done.returncode, flags)
            self.assertNotIn("Traceback", done.stderr)

    def test_review_asks_who_looked_into_each_reason(self):
        """Two of eight agents kept "because the fishmonger hoses down", a guess: the scan called it a fault of style."""
        def causes(line):
            return re.findall(r"(?m)^  cause L(\d+): (.+)$", run(line + "\n", "--review", "--type", "explainer"))
        for line in ("The ground is wet, because the fishmonger hoses down.", "It is wet due to the shop.", "Rust caused by rain.", "The delay is due to rain.", "It is dry, thanks to the sun."):
            self.assertEqual(1, len(causes(line)), line)
        self.assertIn("because the fishmonger hoses down", causes("It is wet, because the fishmonger hoses down.")[0][1])
        self.assertIn("cut the reason and keep the fix", causes("It is wet, because of rain.")[0][1])
        self.assertIn("name whose guess it is", run("It is wet, because of rain.\n", "--review"))
        for line in ("It is wet because [the pipe leaks](log.md).", "Thanks to everyone who came.", "The pump stops because Dr. Jones found a leak ([log](a.md)).", "It stops because it is hot ([log][1]).", "It stops because it is hot, see https://example.com/log.", "`because`"):
            self.assertEqual([], causes(line), line)
        self.assertIn("NOT FINISHED", run("It is wet because of rain.\n", "--review", "--type", "explainer").splitlines()[-1])

    def test_a_plain_scan_does_not_print_the_page(self):
        self.assertNotIn("== review", run("Text.\n"))

    def test_two_files_get_one_line(self):
        out = run_in({"a.md": HEADER, "b.md": HEADER}, "a.md", "b.md")
        self.assertEqual(1, out.count("  next: "), out)

    def test_no_file_gives_no_line(self):
        out = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True).stdout
        self.assertNotIn("next:", out)


if __name__ == "__main__":
    unittest.main()
