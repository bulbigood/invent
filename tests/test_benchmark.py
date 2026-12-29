import hashlib
import json
import re
import tempfile
import unittest
from pathlib import Path

from evals import benchmark as b

ROOT = b.BASE.parents[1]


class Checks(unittest.TestCase):
    def test_snapshot(self):
        expected = {
            "cases.jsonl": "aee551797a566a85e492917b5f6f8840d3d5b27cf6f3f94499d9d6a67122adca",
            "current.md": "9018ae119f39c2c4ee3eda6b0942c116a6812590f2711f123e84b3b8c9ca2b53",
            "absent.md": "88805e19ef035cade22adda0dddbd9ed534487434cc7b40bfb06f6448becda1c",
            "results.json": "4e6b9f32d60b180dfef9b355b4b31fd33a7bb518cb394205b32bd75eeb4c118a",
            "judge.txt": "9d8f90b63a9d8bd6514963fb09f3d7d50f2f4839c5317dbabd56713833edbf27",
        }
        for name, digest in expected.items():
            self.assertEqual(
                hashlib.sha256((b.BASE / name).read_bytes()).hexdigest(), digest
            )
        rows = b.read(b.BASE / "results.json")
        result = b.score(rows)
        self.assertEqual(result["overall"], [19, 7, 10])
        self.assertEqual(result["strict"], [34, 33])
        self.assertEqual(result["matched"], 86894)
        self.assertEqual(result["reasons"], 134)
        self.assertAlmostEqual(result["p"], 0.02895927429)
        self.assertEqual(result["decision"], "C")
        self.assertEqual(result["changed_without"], [])
        with self.assertRaises(ValueError):
            b.score(rows[:-1])
        with self.assertRaises(ValueError):
            b.score(rows[:-1] + rows[:1])
        self.assertIsNone(b.score([dict(r, win="M") for r in rows])["p"])

    def test_blind_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "g01"
            folder.mkdir()
            b.save(
                folder / "answers.json",
                {arm: {"text": arm, "tokens": [1, 2]} for arm in "CA"},
            )
            b.blind(folder)
            with self.assertRaises(FileExistsError):
                b.blind(folder)
            pair = b.read(folder / "sealed/pair.json")
            self.assertEqual(set(pair), {"goal", "A", "B"})
            b.save(folder / "marks.json", {"A": "YU", "B": "YY"})
            b.save(folder / "judge-tokens.json", [3, 4])
            b.save(folder / "reply.json", {"verdict": "A", "reasons": ["fixture"]})
            row = b.decode(folder)
            self.assertEqual(row["win"], pair["A"])
            self.assertEqual(row[row["win"]], "YU")
            (folder / "sealed/pair.json").write_text("{}")
            with self.assertRaises(ValueError):
                b.decode(folder)
            with self.assertRaises(ValueError):
                json.loads('{"A":1,"A":2}', object_pairs_hook=b.unique)

    def test_layout_and_links(self):
        skill = ROOT / "skills/invent/SKILL.md"
        self.assertEqual(list(skill.parent.iterdir()), [skill])
        self.assertEqual(list(ROOT.rglob("SKILL.md")), [skill])
        for doc in [ROOT / "README.md", *(ROOT / "evals").rglob("*.md")]:
            for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf8")):
                if not link.startswith("https://"):
                    self.assertTrue((doc.parent / link).is_file(), link)
