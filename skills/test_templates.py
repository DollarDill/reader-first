"""The templates and type files build each decision-led document one decision at a time (plan 1, task 3).

A decision-led template names, in a comment above each numbered section, the decision that the section waits
on. A type that records findings or facts is drafted whole, so its template has no such comment. The decision
doc, the PRD and the design document hold their user stories in a table: When, I want, So that.

Run: python3 -m unittest skills/test_templates.py
"""
import re
import unittest
from pathlib import Path

SKILLS = Path(__file__).resolve().parent
TEMPLATES = SKILLS / "write-doc/assets/templates"
TYPES = SKILLS / "write-doc/references/types"
DECISION_LED = ("decision-doc", "design-document", "prd", "brd", "threat-model")
WHOLE = ("research-document", "explainer", "reference-guide", "handoff", "plan", "merge-doc", "outcome-review")
WITH_STORIES = ("decision-doc", "design-document", "prd")
SECTION = re.compile(r"^## \d+(\.\d+)? ")
STORIES_HEADER = re.compile(r"^\|.*\| When \| I want \| So that \|")


class DecisionLedTemplates(unittest.TestCase):
    def test_each_numbered_section_names_the_decision_it_waits_on(self):
        for name in DECISION_LED:
            lines = (TEMPLATES / f"{name}.md").read_text().splitlines()
            for n, line in enumerate(lines):
                if SECTION.match(line):
                    with self.subTest(template=name, section=line):
                        self.assertTrue(n > 0 and lines[n - 1].startswith("<!-- Waits on: "),
                                        "the line above the heading names the decision that it waits on")

    def test_types_drafted_whole_have_no_waits_on_comment(self):
        for name in WHOLE:
            with self.subTest(template=name):
                self.assertNotIn("<!-- Waits on:", (TEMPLATES / f"{name}.md").read_text())

    def test_stories_sit_in_a_table(self):
        for name in WITH_STORIES:
            with self.subTest(template=name):
                lines = (TEMPLATES / f"{name}.md").read_text().splitlines()
                self.assertTrue(any(STORIES_HEADER.match(l) for l in lines), "a stories table with When, I want, So that")

    def test_decision_doc_names_its_core_records(self):
        text = (TEMPLATES / "decision-doc.md").read_text()
        for heading in ("### Problem statement", "### User stories", "## 0.5 Open questions", "## 5 Decision"):
            with self.subTest(heading=heading):
                self.assertIn(f"\n{heading}\n", text)

    def test_each_decision_led_type_says_how_it_is_built(self):
        for name in DECISION_LED:
            with self.subTest(type=name):
                self.assertIn("one decision at a time", (TYPES / f"{name}.md").read_text())



class ClassifyChoosesTheDecisionDoc(unittest.TestCase):
    """Plan 1, task 4: classify maps a decision to the decision doc, and the plan names its ladder level."""

    CLASSIFY = SKILLS / "choose-doc-type/references/classify.md"

    def test_a_decision_maps_to_the_decision_doc(self):
        text = self.CLASSIFY.read_text()
        self.assertIn("| Makes a decision | A decision doc |", text)
        self.assertNotIn("one-pager", text.lower())

    def test_plan_lines_name_the_ladder_level(self):
        self.assertIn("Level: the document's level on the work ladder", self.CLASSIFY.read_text())
        for path in sorted(TEMPLATES.glob("*.md")):
            if path.name == "README.md":
                continue
            with self.subTest(template=path.name):
                self.assertRegex(path.read_text(), r"\n6\. Level: ")

    def test_description_keeps_one_pager_as_a_trigger_and_names_the_decision_doc(self):
        skill = (SKILLS / "writing-standard/SKILL.md").read_text()
        description = next(l for l in skill.splitlines() if l.startswith("description:"))
        self.assertIn("decision doc", description)
        self.assertIn("one-pager", description)



class PageModel(unittest.TestCase):
    """Plan 1, task 5: the page model in rules.md section 5."""

    RULES = SKILLS / "writing-standard/references/rules.md"

    def test_rules_say_what_each_part_carries(self):
        self.assertIn("\n### 5.7 What each part carries\n", self.RULES.read_text())

    def test_page_order_names_the_lead_figure(self):
        page_order = self.RULES.read_text().split("### 5.1 Page order")[1].split("### 5.2")[0]
        self.assertIn("Lead figure:", page_order)


class WorkTypesFitAnyTeam(unittest.TestCase):
    """The handoff, plan, merge doc and outcome review ship to every customer, so they hold no one team's way of
    working. A person sets their own with a custom template, which wins over the type's file."""

    WORK = ("handoff", "plan", "merge-doc", "outcome-review")
    ONE_TEAM = re.compile(r"\bthe owner|\bmy calls?\b|WAITING ON YOU|waits on you\b|\bepics?\b|\bstor(y|ies)\b|never by a task ID|"
                          r"nothing is pushed|seven items|debt register|the board\b|one at a time|\bslices?\b|proxy", re.I)

    def test_no_type_or_template_names_one_teams_way_of_working(self):
        for name in self.WORK:
            for path in (TEMPLATES / f"{name}.md", TYPES / f"{name}.md"):
                with self.subTest(file=path.name, folder=path.parent.name):
                    self.assertEqual([m.group(0) for m in self.ONE_TEAM.finditer(re.sub(r"(?m)^6\. Level: .*$", "", path.read_text()))], [])

    def test_a_decision_doc_holds_no_one_owners_habit_either(self):
        for path in (TEMPLATES / "decision-doc.md", TYPES / "decision-doc.md"):
            with self.subTest(file=path):
                self.assertNotRegex(path.read_text(), r"(?i)my call|strategy, money")

    def test_the_handoff_keeps_its_safeguards(self):
        text = (TEMPLATES / "handoff.md").read_text()
        self.assertIn("Never a credential", text)
        self.assertIn("branch `<branch>` at `<commit>`", text)

    def test_each_template_holds_the_sections_that_its_type_lists(self):
        for name in set(self.WORK) - {"merge-doc"}:        # one screen, with no sections: test_merge_doc_type.py
            listed = re.findall(r"^\d+\. ([^:]+): ", (TYPES / f"{name}.md").read_text(), re.M)
            held = re.findall(r"^## \d+ (.+)$", (TEMPLATES / f"{name}.md").read_text(), re.M)
            with self.subTest(type=name):
                self.assertTrue(listed)
                self.assertEqual(listed, held)


class ACustomTemplateWins(unittest.TestCase):
    LOOKUP = SKILLS / "writing-standard/references/lookup.md"

    def test_the_lookup_says_what_a_custom_template_sets_and_what_it_does_not(self):
        text = self.LOOKUP.read_text()
        self.assertIn("### A custom template sets the shape", text)
        part = text.split("### A custom template sets the shape")[1]
        for needle in ("wins over", "comments", "new name", "safety.md", "scan checker"):
            with self.subTest(needle=needle):
                self.assertIn(needle, part)

    def test_the_phases_that_use_a_template_follow_that_rule(self):
        for phase in ("write-doc", "review-doc", "choose-doc-type"):
            with self.subTest(phase=phase):
                self.assertIn("#a-custom-template-sets-the-shape", (SKILLS / phase / "SKILL.md").read_text())

    def test_the_description_loads_for_each_work_type_and_for_a_persons_own_template(self):
        skill = (SKILLS / "writing-standard/SKILL.md").read_text()
        description = next(l for l in skill.splitlines() if l.startswith("description:"))
        for needle in ("handoff", "plan", "merge doc", "outcome review", "own template"):
            with self.subTest(needle=needle):
                self.assertIn(needle, description)


class EachDocumentNamesItsProject(unittest.TestCase):
    """The owner, 2027-01-01: each document names its project in the line at its top."""

    def test_each_header_line_starts_with_the_project(self):
        own = sorted((SKILLS.parent / ".reader-first/templates").glob("*.md"))
        for path in sorted(TEMPLATES.glob("*.md")) + own:
            for line in path.read_text().splitlines():
                if "Owner: <name>" in line:
                    with self.subTest(template=path):
                        self.assertTrue(line.startswith("Project: <name> | Owner: <name>"), line)


class ARuleFileOpensInOneRead(unittest.TestCase):
    """A command shows an agent 30,000 characters. The rules file held 34,490 on 2027-01-01, so its end was cut."""

    def test_the_rules_and_the_evidence_rules_each_fit(self):
        for name in ("rules.md", "evidence.md"):
            self.assertLess((SKILLS / "writing-standard/references" / name).stat().st_size, 29_500, name)

    def test_the_rules_open_with_the_rule_for_sources(self):
        """An agent read rules.md alone on 2027-01-01, and wrote a guess from the notes as a cause."""
        top = (SKILLS / "writing-standard/references/rules.md").read_text().split("Contents:")[0]
        self.assertIn("](evidence.md)", top)
        self.assertIn("guess", top)

    def test_the_phases_that_load_the_rules_load_both(self):
        for phase in ("write-doc", "review-doc"):
            self.assertIn("references/evidence.md)", (SKILLS / phase / "SKILL.md").read_text())


class TheResearchFormIsOnePage(unittest.TestCase):
    def test_the_page_holds_an_answer_a_figure_and_a_table(self):
        page = (TEMPLATES / "research-document.md").read_text()
        for needle in ("Figure 1:", "| What we found | Source |", "| Open: "):
            self.assertIn(needle, page)
        self.assertNotRegex(page, r"(?m)^(Contents:|> \[!IMPORTANT\]|## \d|## References|## Appendix)")

    def test_the_proof_file_keeps_the_confidence_and_the_evidence(self):
        proof = (SKILLS / "write-doc/assets/research-document.proof.md").read_text()
        for needle in ("HIGH:", "Why it matters:", "## Alternatives", "## Gaps", "## References"):
            self.assertIn(needle, proof)


class DiagramsCarryTheDecisionDoc(unittest.TestCase):
    """Plan 3, task 5: the decision doc's problem section opens with a figure of the problem."""

    def test_the_problem_section_opens_with_its_figure(self):
        text = (SKILLS / "write-doc/assets/templates/decision-doc.md").read_text()
        problem = text[text.index("## 0 Problem"):text.index("### Problem statement")]
        self.assertIn("### Figure 1:", problem)
        self.assertIn("![", problem)

    def test_the_type_asks_for_the_figure_and_one_line_fields(self):
        text = (SKILLS / "write-doc/references/types/decision-doc.md").read_text()
        self.assertIn("pain marked", text)
        self.assertIn("one line", text)


if __name__ == "__main__":
    unittest.main()
