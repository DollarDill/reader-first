"""Slice 5 of the any-setup build, seam T1: the setup skill writes the settings, and makes a board that works.

setup.py shows what it will write, and writes only with --write, which the skill runs after the user's yes. The board
tests skip where the backlog command is missing.

Run: python3 -m unittest skills/test_setup.py
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILLS = Path(__file__).resolve().parent
SKILL = SKILLS / "setup" / "SKILL.md"
SCRIPT = SKILLS / "setup" / "scripts" / "setup.py"
READER = SKILLS / "writing-standard" / "scripts" / "settings.py"
HAS_BACKLOG = shutil.which("backlog")
CARD = "TASK" + "-"                 # the prefix of a new board's cards


class Case(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name).resolve()
        self.repo, self.config = self.tmp / "my shop", self.tmp / "config"
        self.repo.mkdir()
        self.file = self.config / "reader-first" / "ways-of-working.md"
        self.env = dict(os.environ, XDG_CONFIG_HOME=str(self.config), BACKLOG_CWD=str(self.repo))
        self.git("init", "-qb", "main", ".")

    def git(self, *args):
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", *args], cwd=self.repo, check=True,
                       capture_output=True)

    def files(self):
        return sorted(str(p) for p in self.tmp.rglob("*") if ".git" not in p.parts)

    def setup(self, *args, code=0, env=None):
        out = subprocess.run([sys.executable, "-I", str(SCRIPT), *args], cwd=self.repo, env=env or self.env,
                             capture_output=True, text=True)
        self.assertEqual(out.returncode, code, out.stdout + out.stderr)
        return out.stdout

    def read(self):
        out = subprocess.run([sys.executable, "-I", str(READER), "--json"], cwd=self.repo, env=self.env,
                             capture_output=True, text=True)
        return json.loads(out.stdout)

    def backlog(self, *args):
        out = subprocess.run(["backlog", *args], cwd=self.repo, env=self.env, capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
        return out.stdout


class NoBoard(Case):
    ASK = ("--board", "none", "--merge", "local", "--open", "code -r -g {file}:{line}", "--papers", ".internal")

    def test_without_write_it_shows_the_file_and_changes_nothing(self):
        before = self.files()
        out = self.setup(*self.ASK)
        self.assertEqual(self.files(), before)
        for part in (str(self.file), "board: none", "open: code -r -g {file}:{line}", "nothing is written yet"):
            self.assertIn(part, out)

    def test_with_write_the_reader_finds_the_answers_and_no_fault(self):
        self.setup(*self.ASK, "--write", env=dict(self.env, PATH="/usr/bin:/bin"))
        got = self.read()
        self.assertEqual((got["set_up"], got["board"], got["open"], got["faults"]),
                         (True, "none", "code -r -g {file}:{line}", []))
        self.assertEqual([p.name for p in self.repo.iterdir()], [".git"])

    def test_it_keeps_the_rest_of_the_users_file_and_never_doubles_the_section(self):
        self.file.parent.mkdir(parents=True)
        self.file.write_text("# Ways of working\n\n## Tone\n\nPlain words.\n\n## Settings\n\n```text\nmerge: local\nlabels: ~/l.md\n"
                             "trusted: /other\n```\n\n## Definition of done\n\n- Tests pass\n")
        for _ in range(2):
            self.setup(*self.ASK[:2], "--merge", "pull-request", "--write")
        text = self.file.read_text()
        self.assertEqual(text.count("## Settings"), 1)
        for kept in ("Plain words.", "- Tests pass", "labels: ~/l.md", "/other"):
            self.assertIn(kept, text)
        self.assertEqual((self.read()["merge"], self.read()["done"]), ("pull-request", ["Tests pass"]))

    def test_it_changes_only_the_settings_lines(self):
        old = ("# Mine\r\n\r\n```text\r\n## Settings\r\nnot the real one\r\n```\r\n\r\n## Settings\r\n\r\nWhy we do this.\r\n\r\n"
               "```text\r\n# a note\r\nmerge: local\r\nopen: vim {file}\r\n```\r\n\r\n### More\r\n\r\nKeep me.\r\n\r\n## Tone\r\n\r\nPlain")
        self.file.parent.mkdir(parents=True)
        self.file.write_bytes(old.encode())
        self.setup("--board", "none", "--merge", "pull-request", "--open", "", "--write")
        self.assertEqual(self.file.read_bytes().decode(), old.replace("merge: local", "merge: pull-request")
                         .replace("open: vim {file}\r\n", "board: none\r\n"))

    def test_a_file_that_it_cannot_read_whole_is_left_alone(self):
        self.file.parent.mkdir(parents=True)
        for body in (b"# Mine\n" + b"x" * 30_000 + b"\nlast\n", b"# Mine \xff\n"):
            self.file.write_bytes(body)
            self.setup(*self.ASK, "--write", code=1)
            self.assertEqual(self.file.read_bytes(), body)

    def test_a_bad_answer_or_a_linked_file_changes_nothing(self):
        before = self.files()
        for bad in (("--merge", "rebase"), ("--open", "x\nmerge: local"), ("--papers", "../out"), ("--board", "~/gone")):
            with self.subTest(bad=bad):
                self.setup("--board", "none", *bad, "--write", code=1)
                self.assertEqual(self.files(), before)
        self.file.parent.mkdir(parents=True)
        self.file.symlink_to(self.tmp / "elsewhere.md")
        self.setup(*self.ASK, "--write", code=1)
        self.assertFalse((self.tmp / "elsewhere.md").exists())

    def test_what_the_reader_would_not_read_back_is_never_written(self):
        """Review of 2026-12-29: each case printed "written:" while the reader saw something else."""
        block = "## Settings\n\n```text\nmerge: local\n```\n"
        cases = {"a tilde fence": (block.replace("```", "~~~"), ()), "a setting twice": (block.replace("local\n", "local\nmerge: local\n"), ()),
                 "two sections": (block + "\n" + block, ()), "too long after it": ("x" * 19_980 + "\n", ()),
                 "a credential": (block, ("--open", "x --token=abcdefgh {file}")), "a hidden line": (block, ("--open", "x\rmerge: local"))}
        self.file.parent.mkdir(parents=True)
        for name, (text, more) in cases.items():
            with self.subTest(case=name):
                self.file.write_text(text)
                out = self.setup("--board", "none", "--merge", "pull-request", *more, "--write", code=1)
                self.assertIn("nothing in", out)
                self.assertEqual(self.file.read_text(), text)

    def test_with_no_backlog_command_it_says_how_to_get_it(self):
        out = self.setup("--board", ".", "--write", code=1, env=dict(self.env, PATH="/usr/bin:/bin"))
        self.assertIn("npm install -g backlog.md", out)
        self.assertFalse(self.file.exists())


@unittest.skipUnless(HAS_BACKLOG, "the backlog command is not installed")
class ABoardInTheProject(Case):
    def test_a_new_board_takes_a_customers_first_cards(self):
        self.assertIn("Waiting on me", self.setup("--board", "."))
        self.assertFalse((self.repo / "backlog").exists())
        self.setup("--board", ".", "--write")
        got = self.read()
        self.assertEqual((got["board"], got["faults"], got["set_up"]), (str(self.repo), [], True))
        self.backlog("task", "create", "Shoppers can pay", "--project", ".", "--type", "epic")
        self.backlog("task", "create", "I pay by card", "--project", ".", "--type", "story", "-p", CARD + "1")
        self.backlog("task", "create", "The form", "--project", ".", "-p", CARD + "1.1", "-s", "In Progress", "-a", "@claude")
        self.backlog("task", "edit", CARD + "1.1", "--project", ".", "-s", "Waiting on me")
        self.assertFalse((self.repo / "AGENTS.md").exists(), "the user did not ask for a change to their instruction file")

    def test_a_board_that_exists_keeps_its_columns_types_and_cards(self):
        self.backlog("init", "Shop", "--defaults", "--no-agent-instructions")
        config = self.repo / "backlog" / "config.yml"
        text = re.sub(r"(?m)^statuses:.*$", 'statuses:\n  - "Ideas"\n  - "Doing"\n  - "Shipped"', config.read_text())
        config.write_text(text + 'types: ["task", "wish"]\n')
        self.backlog("task", "create", "Old card", "--type", "wish", "-s", "Doing")
        self.setup("--board", ".", "--write")
        self.assertEqual(self.backlog("config", "get", "statuses").strip(), "Ideas, Doing, Waiting on me, Shipped")
        self.assertEqual(self.backlog("config", "get", "types").strip(), "epic, story, task, wish")
        self.assertIn("Old card", self.backlog("task", "list", "--plain"))
        same = config.read_text()
        self.setup("--board", ".", "--write")
        self.assertEqual(config.read_text(), same)

    FORMS = {        # each is valid to Backlog.md: setup adds what is missing, or says what to add, and harms nothing
        "a blank line in a list": 'statuses:\n  - To Do\n\n  - Done\ntypes:\n  - task\n\n  - wish\nx-team: a\nport2: 5\n',
        "comments": 'statuses: # mine\n  - To Do # first ]\n  # soon\n  - Done\ntypes: ["task", "wish"] # two ]\n',
        "quotes": """statuses: ['It''s new', "Back \\"log\\"", 'A, B', Done]\ntypes: ['task']\n""",
        "brackets over lines": 'statuses: [\n  "To Do", # one ]\n  "Done"\n]\ntypes: ["task"]\n',
        "a quoted key": '"statuses": ["Backlog", "Doing", "Shipped"]\ntypes: ["task"]\n',
        "an anchor": 'statuses: &s ["Backlog", "Shipped"]\ntypes: ["task"]\n',
        "a quoted types key": 'statuses: ["Backlog", "Shipped"]\n"types": ["task"]\n',
        "windows line ends": 'statuses: ["Backlog", "Shipped"]\r\ntypes: ["task"]\r\n',
    }

    def test_no_form_of_an_existing_list_is_damaged(self):
        self.backlog("init", "Shop", "--defaults", "--no-agent-instructions")
        self.backlog("task", "create", "Old card")
        config = self.repo / "backlog" / "config.yml"
        rest = re.sub(r"(?m)^(statuses|types|default_status):.*\n", "", config.read_text())
        for name, form in self.FORMS.items():
            with self.subTest(form=name):
                config.write_bytes((rest + form).encode())
                was = [self.backlog("config", "get", key).strip() for key in ("statuses", "types")]
                out = subprocess.run([sys.executable, "-I", str(SCRIPT), "--board", ".", "--write"], cwd=self.repo, env=self.env,
                                     capture_output=True, text=True)
                now = [self.backlog("config", "get", key).strip() for key in ("statuses", "types")]
                if out.returncode:
                    self.assertEqual(config.read_bytes(), (rest + form).encode())
                    self.assertRegex(out.stdout, "Waiting on me|epic")
                else:
                    self.assertEqual(now[0].replace("Waiting on me, ", "", 1), was[0])
                    self.assertEqual(now[1], "epic, story, " + was[1])
                    kept = [line for line in form.splitlines() if "[" not in line]
                    self.assertFalse([line for line in kept if line not in config.read_text().splitlines()])
                self.backlog("task", "list", "--plain")

    def test_the_column_lands_before_the_last_one_with_no_newline_at_the_end(self):
        """Review of 2026-12-29: the column went before Doing, and the check passed it."""
        self.backlog("init", "shop", "--defaults", "--no-agent-instructions")
        config = self.repo / "backlog" / "config.yml"
        rows = [r for r in config.read_text().splitlines() if not r.startswith("statuses:")]
        config.write_text("\n".join(rows + ["statuses:", "  - To Do", "  - Doing", "  - Done"]))
        self.setup("--board", ".", "--write")
        self.assertEqual(self.backlog("config", "get", "statuses").strip(), "To Do, Doing, Waiting on me, Done")

    def test_a_folder_name_that_holds_shell_code_is_refused_before_any_write(self):
        self.repo = self.tmp / "a$(id)b"
        self.repo.mkdir()
        self.git("init", "-qb", "main", ".")
        self.assertIn("shell", self.setup("--board", ".", "--write", code=1))
        self.assertFalse(self.file.exists())
        self.assertFalse((self.repo / "backlog").exists())
        hub = self.tmp / "hub"
        for folder in (hub, self.repo):
            (folder / "backlog").mkdir(parents=True)
            (folder / "backlog" / "config.yml").write_text('project_name: "x"\n')
        self.assertIn("shell", self.setup("--board", str(hub), "--write", code=1))
        self.assertFalse(self.file.exists())

    def test_a_linked_configuration_is_left_as_a_link(self):
        self.backlog("init", "shop", "--defaults", "--no-agent-instructions")
        config, shared = self.repo / "backlog" / "config.yml", self.repo / "shared.yml"
        config.rename(shared)
        config.symlink_to("../shared.yml")
        before = shared.read_text()
        self.assertIn("link", self.setup("--board", ".", "--write", code=1))
        self.assertTrue(config.is_symlink())
        self.assertEqual(shared.read_text(), before)

    def test_a_board_that_links_out_of_the_project_is_not_touched(self):
        for full in (True, False):
            with self.subTest(full=full):
                out = self.tmp / f"out{full}"
                out.mkdir()
                if full:
                    (out / "config.yml").write_text('project_name: "x"\nstatuses: ["To Do", "Done"]\n')
                (self.repo / "backlog").symlink_to(out)
                before = {p: p.read_bytes() for p in out.rglob("*") if p.is_file()}
                self.assertIn("link", self.setup("--board", ".", "--write", code=1))
                self.assertEqual({p: p.read_bytes() for p in out.rglob("*") if p.is_file()}, before)
                (self.repo / "backlog").unlink()

    def test_a_relative_board_is_saved_as_a_full_path(self):
        self.setup("--board", "./", "--write")
        self.assertIn("board: .\n", self.file.read_text())
        (self.repo / "sub").mkdir()
        shutil.copytree(self.repo / "backlog", self.repo / "sub" / "backlog")
        self.setup("--board", "sub", "--write")
        self.assertRegex(self.file.read_text(), r"board: (/|~/).*/sub\n")

    def test_a_separate_board_is_named_and_not_changed(self):
        hub = self.tmp / "hub"
        hub.mkdir()
        subprocess.run(["backlog", "init", "Hub", "--defaults", "--no-git", "--no-agent-instructions"], cwd=hub,
                       env=dict(self.env, BACKLOG_CWD=str(hub)), check=True, capture_output=True)
        same = (hub / "backlog" / "config.yml").read_text()
        out = self.setup("--board", str(hub), "--write")
        self.assertEqual((hub / "backlog" / "config.yml").read_text(), same)
        self.assertIn("no column named", out)
        self.assertEqual(self.read()["board"], str(hub))


class SetupSkill(unittest.TestCase):
    def text(self):
        return SKILL.read_text() if SKILL.exists() else ""

    def test_it_asks_at_most_four_questions_each_with_a_default(self):
        rows = re.findall(r"(?m)^\| (\d) \|", self.text())
        self.assertEqual(rows, ["1", "2", "3", "4"])
        self.assertIn("one at a time", self.text())

    def test_it_shows_before_it_writes_and_writes_only_after_a_yes(self):
        t = self.text()
        self.assertLess(t.index("without `--write`"), t.index("with `--write`"))
        self.assertRegex(t, r"with `--write`[^.]*only after[^.]*yes|only after[^.]*yes[^.]*with `--write`")

    def test_the_trust_that_it_writes_is_said_to_the_user(self):
        self.assertRegex(self.text(), r"trusts[^\n]*command")

    def test_it_says_that_the_answers_hold_for_every_project(self):
        self.assertRegex(self.text(), r"every project")

    def test_the_board_is_offered_for_the_main_branch(self):
        """The stranger's trial, 2026-12-29: the board went to a side branch, so main had none."""
        self.assertRegex(self.text(), r"ask whether you can commit[^.]*`backlog/`[^.]*main branch")

    def test_the_reader_offers_this_skill(self):
        self.assertIn("`setup`", READER.read_text())


if __name__ == "__main__":
    unittest.main()
