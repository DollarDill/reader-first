"""Each skill's SKILL.md frontmatter parses, as Copilot CLI drops a skill whose YAML does not.

Also tests standard P-08: each sentence of each skill's description holds at most 25 words.

Run: python3 -m unittest skills/test_skill_frontmatter.py
"""
import re
import unittest
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
# The skills that the plugin ships, then those that serve this repository alone, such as release.
SKILLS = sorted(HERE.glob("*/SKILL.md")) + sorted(HERE.parent.glob(".claude/skills/*/SKILL.md"))


def load_frontmatter(path):
    text = path.read_text()
    assert text.startswith("---\n"), "no frontmatter"
    return yaml.safe_load(text.split("---\n")[1])


class SkillFrontmatterCheck(unittest.TestCase):
    def test_frontmatter_parses(self):
        for path in SKILLS:
            with self.subTest(skill=path.parent.name):
                meta = load_frontmatter(path)
                self.assertEqual(meta["name"], path.parent.name)
                self.assertIsInstance(meta["description"], str)
                self.assertLessEqual(
                    len(meta["description"]), 1024,
                    "the Agent Skills specification caps a description at 1,024 characters")

    def test_description_sentences_hold_at_most_25_words(self):
        for path in SKILLS:
            with self.subTest(skill=path.parent.name):
                meta = load_frontmatter(path)
                sentences = re.split(r"(?<=[.!?])\s+", meta["description"].strip())
                for sentence in sentences:
                    words = len(sentence.split())
                    self.assertLessEqual(words, 25, f"{words} words: {sentence!r}")


if __name__ == "__main__":
    unittest.main()
