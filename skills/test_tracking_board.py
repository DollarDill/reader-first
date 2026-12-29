"""Slice 1's check: the commands that the tracking skill names write each record on a scratch board.

A scratch workspace stands in for the owner's board: a hub project with an epic, a story and a Tech debt
epic, and a repository's own project with the prefix SHOP. The test runs the skill's commands and reads each record
back: a work item that names its story, a debt task that names the Tech debt epic, and a proposed decision record
linked from the story's card. It also checks the skill's rule that a card write needs --project . once the
workspace lists a project. No real board is touched. The test skips where the backlog command is missing, such as
the eval container.

Run: python3 -m unittest skills/test_tracking_board.py
"""
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

SKILL = (Path(__file__).resolve().parent / "tracking" / "SKILL.md").read_text()
BACKLOG = shutil.which("backlog")


def run(cwd, *args, check=True):
    env = dict(os.environ, BACKLOG_CWD=str(cwd))
    out = subprocess.run(["backlog", *args], cwd=cwd, env=env, capture_output=True, text=True)
    if check and out.returncode:
        raise AssertionError(f"backlog {' '.join(args)} failed: {out.stdout}{out.stderr}")
    return out.stdout + out.stderr


def new_id(output):
    m = re.search(r"tasks/((?:task|shop)-\d+(?:\.\d+)?) ", output)
    assert m, output
    return m.group(1).upper()


@unittest.skipUnless(BACKLOG, "the backlog command is not installed")
class TrackingOnAScratchBoard(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="tracking-board-"))
        cls.hub, cls.repo = cls.tmp / "hub", cls.tmp / "repo"
        for folder, name, prefix in ((cls.hub, "hub", "task"), (cls.repo, "shop", "shop")):
            folder.mkdir()
            run(folder, "init", name, "--defaults", "--no-git", "--task-prefix", prefix,
                "--check-branches", "false", "--include-remote", "false", "--auto-open-browser", "false")
        config = cls.hub / "backlog" / "config.yml"
        text = config.read_text()
        text = re.sub(r'statuses: \[.*\]', 'statuses: ["To Do", "In Progress", "Waiting on me", "Done"]', text)
        text = re.sub(r'types: \[', 'types: ["epic", "story", ', text) if "types:" in text else text + 'types: ["epic", "story", "task"]\n'
        config.write_text(text)
        cls.epic = new_id(run(cls.hub, "task", "create", "The tracking build", "--type", "epic"))
        cls.story = new_id(run(cls.hub, "task", "create", "Slice 1 of 12: records on the board", "--type", "story",
                               "-p", cls.epic))
        cls.debt_epic = new_id(run(cls.hub, "task", "create", "Tech debt in the shop", "--type", "epic"))

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def test_a_work_item_names_its_story(self):
        self.assertIn("--ref <story reference>", SKILL)
        wid = new_id(run(self.repo, "task", "create", "Write the skill", "--ref", f"hub:{self.story}"))
        self.assertTrue(wid.startswith("SHOP-"))
        self.assertIn(f"hub:{self.story}", run(self.repo, "task", "view", wid, "--plain"))

    def test_a_shortcut_is_a_debt_task_that_names_the_debt_epic(self):
        self.assertRegex(SKILL, r"names the comment's file and the project's Tech debt epic")
        did = new_id(run(self.repo, "task", "create", "Retry count is hard-coded in src/retry.py", "-l", "debt",
                         "--ref", f"hub:{self.debt_epic}", "--ref", "src/retry.py"))
        view = run(self.repo, "task", "view", did, "--plain")
        self.assertIn("debt", view)
        self.assertIn(f"hub:{self.debt_epic}", view)

    def test_a_decision_record_stays_proposed_and_is_linked_from_its_card(self):
        self.assertIn('backlog decision create "<the decision in one line>" --project . -s proposed', SKILL)
        self.assertIn("backlog task edit <card> --project . --add-decision <decision ID>", SKILL)
        out = run(self.hub, "decision", "create", "Keep three retries", "--project", ".", "-s", "proposed", "--plain")
        dec = re.search(r"decision-\d+", out).group(0)
        self.assertRegex(run(self.hub, "decision", "view", dec, "--plain"), r"Status: proposed")
        run(self.hub, "task", "edit", self.story, "--project", ".", "--add-decision", dec)
        self.assertIn(dec, run(self.hub, "task", "view", self.story, "--plain"))

    def test_a_new_customers_first_records_go_on_their_one_board(self):
        """One repository, one board, after the config change that the setup skill makes: slice 2 of the any-setup build."""
        story = new_id(run(self.hub, "task", "create", "As a shopper, I pay by card", "--project", ".", "--type", "story",
                           "-p", self.epic))
        out = run(self.hub, "task", "create", "Add the payment form", "--project", ".", "-p", story, "-s", "In Progress",
                  "-a", "@claude")
        item = re.search(r"TASK-[\d.]+", out).group(0)
        run(self.hub, "task", "edit", story, "--project", ".", "-s", "Waiting on me", "--add-ref", "docs/work/handoff/a.md")
        self.assertIn(item, run(self.hub, "task", "list", "--plain", "--project", ".", "--parent", story))
        self.assertIn("Waiting on me", run(self.hub, "task", "view", story, "--plain"))

    def test_a_card_write_needs_project_dot_once_the_workspace_lists_a_project(self):
        self.assertIn("Add `--project .` to each command that writes a card or a decision record", SKILL)
        ws = self.tmp / "ws"
        shutil.copytree(self.hub, ws)
        (ws / "projects").mkdir()
        (ws / "projects" / "shop").symlink_to(self.repo)
        run(ws, "workspace", "add", "./projects/shop")
        refused = run(ws, "task", "edit", self.story, "-s", "Waiting on me", check=False)
        self.assertIn("--project", refused)
        run(ws, "task", "edit", self.story, "-s", "Waiting on me", "--project", ".")
        self.assertIn("Waiting on me", run(ws, "task", "view", self.story, "--plain", "--project", "."))
        run(ws, "decision", "create", "Keep two retries", "--project", ".", "-s", "proposed", "--plain")
        run(ws, "task", "edit", self.story, "--project", ".", "-s", "Done")
        self.assertIn("Done", run(ws, "task", "view", self.story, "--plain", "--project", "."))


if __name__ == "__main__":
    unittest.main()
