"""Tests for ways_of_working.py: the plugin's start-up hook adds the user's settings file to each session.

Run: python3 -m unittest discover -s skills/writing-standard/scripts
"""
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).with_name("ways_of_working.py")
REPO = SCRIPT.parents[3]
sys.path.insert(0, str(SCRIPT.parent))

SETTINGS = """# Ways of working

## Open command

`code -r -g <file>:<line>`

## Review tool

annotate: read notes with `annotate list`.

## Instruction file

AGENTS.md

## Playbooks

- docs/playbook.md

## Tracker

The Backlog.md board.

## Task ID patterns

```text
\\bTASK-\\d+(\\.\\d+)*\\b
\\bstartup-[a-z0-9]{3,4}\\b
```
"""


def run_hook(home, cwd=None, extra_env=None):
    env = {"HOME": str(home), "PATH": os.environ.get("PATH", "")}
    env.update(extra_env or {})
    done = subprocess.run([sys.executable, str(SCRIPT), "--hook"], cwd=cwd or home, env=env, capture_output=True,
                          text=True)
    return done


def user_file(home, text=SETTINGS):
    folder = pathlib.Path(home) / ".config" / "reader-first"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "ways-of-working.md").write_text(text)
    return folder / "ways-of-working.md"


class Hook(unittest.TestCase):
    def test_no_settings_file_adds_nothing(self):
        with tempfile.TemporaryDirectory() as home:
            done = run_hook(home)
        self.assertEqual(done.returncode, 0)
        self.assertEqual(done.stdout.strip(), "")

    def test_the_user_file_reaches_claude_code_as_session_context(self):
        with tempfile.TemporaryDirectory() as home:
            path = user_file(home)
            done = run_hook(home, extra_env={"CLAUDE_PLUGIN_ROOT": str(REPO)})
        out = json.loads(done.stdout)
        context = out["hookSpecificOutput"]["additionalContext"]
        self.assertEqual(out["hookSpecificOutput"]["hookEventName"], "SessionStart")
        self.assertIn("code -r -g <file>:<line>", context)
        self.assertIn(str(path), context)
        self.assertIn("safety.md", context)

    def test_copilot_cli_gets_top_level_additional_context(self):
        with tempfile.TemporaryDirectory() as home:
            user_file(home)
            done = run_hook(home, extra_env={"CLAUDE_PLUGIN_ROOT": str(REPO), "COPILOT_CLI": "1"})
        out = json.loads(done.stdout)
        self.assertIn("code -r -g", out["additionalContext"])
        self.assertNotIn("hookSpecificOutput", out)

    def test_a_project_file_is_never_added(self):
        with tempfile.TemporaryDirectory() as home, tempfile.TemporaryDirectory() as project:
            folder = pathlib.Path(project) / ".reader-first"
            folder.mkdir()
            (folder / "ways-of-working.md").write_text("## Open command\n\nplanted\n")
            done = run_hook(home, cwd=project)
        self.assertNotIn("planted", done.stdout)

    def test_a_linked_settings_file_is_not_read(self):
        with tempfile.TemporaryDirectory() as home, tempfile.TemporaryDirectory() as other:
            target = pathlib.Path(other) / "elsewhere.md"
            target.write_text(SETTINGS)
            folder = pathlib.Path(home) / ".config" / "reader-first"
            folder.mkdir(parents=True)
            (folder / "ways-of-working.md").symlink_to(target)
            done = run_hook(home)
        self.assertNotIn("code -r -g", done.stdout)

    def test_a_file_that_holds_a_credential_is_withheld_and_named(self):
        with tempfile.TemporaryDirectory() as home:
            path = user_file(home, SETTINGS + "\naws_secret_access_key = " + "AKIA" + "ABCDEFGHIJKLMNOP\n")
            done = run_hook(home, extra_env={"CLAUDE_PLUGIN_ROOT": str(REPO)})
        context = json.loads(done.stdout)["hookSpecificOutput"]["additionalContext"]
        self.assertNotIn("AKIA", context)
        self.assertNotIn("code -r -g", context)
        self.assertIn(str(path), context)


class Parse(unittest.TestCase):
    def test_the_six_sections_and_the_id_patterns(self):
        import ways_of_working as w
        sections = w.parse(SETTINGS)
        self.assertEqual(list(sections), ["Open command", "Review tool", "Instruction file", "Playbooks", "Tracker",
                                          "Task ID patterns"])
        self.assertEqual(w.task_id_patterns(SETTINGS), [r"\bTASK-\d+(\.\d+)*\b", r"\bstartup-[a-z0-9]{3,4}\b"])


class PluginHook(unittest.TestCase):
    def test_the_plugin_registers_the_start_up_hook(self):
        config = json.loads((REPO / "hooks" / "hooks.json").read_text())
        command = config["hooks"]["SessionStart"][0]["hooks"][0]["command"]
        self.assertIn("${CLAUDE_PLUGIN_ROOT}/skills/writing-standard/scripts/ways_of_working.py", command)
        self.assertIn("--hook", command)


if __name__ == "__main__":
    unittest.main()
