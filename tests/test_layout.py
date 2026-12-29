import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Checks(unittest.TestCase):
    def test_layout_and_links(self):
        skill = ROOT / "skills/invent/SKILL.md"
        self.assertEqual(list(skill.parent.iterdir()), [skill])
        self.assertEqual(list(ROOT.rglob("SKILL.md")), [skill])
        for doc in [ROOT / "README.md", *(ROOT / "evals").rglob("*.md")]:
            for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf8")):
                if not link.startswith("https://"):
                    self.assertTrue((doc.parent / link).is_file(), link)
