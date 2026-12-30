"""Offline checks for the main prompt set and its use in INV-37."""

import csv
import hashlib
import itertools
import json
from pathlib import Path
import unittest


EVALS = Path(__file__).resolve().parents[1] / "evals"
CASES = EVALS / "cases.jsonl"
STUDY = EVALS / "INV-37"


class MainCases(unittest.TestCase):
    def test_prompts(self):
        rows = [json.loads(line) for line in CASES.read_text(encoding="utf-8").splitlines()]
        expected = [
            f"{prefix}-{domain}{section}"
            for section, prefixes in enumerate(
                ("NF", "NFP", "NFR", "NFR", "NFR", "X", "X", "X", "X"), 1
            )
            for domain in "HTC"
            for prefix in prefixes
        ]
        self.assertEqual([row["id"] for row in rows], expected)
        self.assertEqual(len({row["prompt"].casefold() for row in rows}), 54)
        for row in rows:
            self.assertEqual(set(row), {"id", "prompt"})
            self.assertTrue(row["prompt"].strip())
            self.assertEqual(row["prompt"], row["prompt"].strip())
            self.assertNotRegex(row["prompt"], r"INV-37|[NFPRX]-[HTC][1-9]")


class Study37(unittest.TestCase):
    def test_frozen_inputs(self):
        for path, digest in (
            (CASES, "54e1bb027144c54f0d795f41cd5c430c21bd0583d3b61824bb70fc85abacd93a"),
            (STUDY / "invent-combined.md", "3a5f332f0943270540d1a18b4e0179a8a9e32502fc9880920a508d159df0d1c9"),
        ):
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path)

    def test_report_coverage(self):
        ids = [json.loads(line)["id"] for line in CASES.read_text(encoding="utf-8").splitlines()]
        with (STUDY / "audit.csv").open(encoding="utf-8", newline="") as data:
            observations = list(csv.DictReader(data))
        self.assertCountEqual(
            [(row["pair"], row["id"]) for row in observations],
            itertools.product(("AB", "BC", "AC"), ids),
        )
        self.assertEqual(sum(int(row["reason_entries"]) for row in observations), 1296)
        for row in observations:
            self.assertTrue(row["reason_review"].strip())
            self.assertIn(row["primary"], {"C", "R", "M"})
            self.assertIn(row["mirror"], {"C", "R", "M"})
            case = row["id"]
            family = {"4": "3", "5": "3", "6": "1"}.get(case[-1], case[-1])
            self.assertEqual(row["fam"], case[-2] + family)
