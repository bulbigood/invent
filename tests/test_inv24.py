"""Offline integrity checks for the English practical-invention study."""

import hashlib
import json
from pathlib import Path
import re
import unittest


STUDY = Path(__file__).resolve().parents[1] / "evals" / "INV-24"


class PracticalInvention(unittest.TestCase):
    def test_goal_and_assessment_coverage(self):
        expected = [
            f"{block}{topic}-{case:02}"
            for block in "HTC"
            for topic in range(1, 6)
            for case in range(1, 9)
        ]
        lines = (STUDY / "cases.jsonl").read_text(encoding="utf-8").splitlines()
        rows = [json.loads(line) for line in lines]
        self.assertEqual([row["id"] for row in rows], expected)
        self.assertEqual(len({row["prompt"].casefold() for row in rows}), 120)
        for row in rows:
            self.assertEqual(set(row), {"id", "prompt"})
            prompt = row["prompt"]
            self.assertTrue(prompt and prompt == prompt.strip())
            self.assertNotRegex(prompt, r"INV-2[34]|[HTC][1-5]-0[1-8]")

        notes = (STUDY / "assessment.md").read_text(encoding="utf-8")
        checks = re.findall(r"^\| ([HTC]\d-\d\d) \| ([^|\n]+) \| ([^|\n]+) \|$", notes, re.M)
        self.assertEqual([key for key, _, _ in checks], expected)
        for _, requirement, probe in checks:
            self.assertTrue(requirement.strip() and probe.strip())

    def test_arm_difference(self):
        control = (STUDY / "control.md").read_bytes()
        treatment = (STUDY / "treatment.md").read_bytes()
        self.assertEqual(control, control.strip())
        self.assertEqual(treatment, treatment.strip())
        prefix = control + b"\n\n"
        self.assertTrue(treatment.startswith(prefix))
        # Compare with the pinned source bytes, not a future live skill revision.
        original = treatment[len(prefix):] + b"\n"
        self.assertEqual(
            hashlib.sha256(original).hexdigest(),
            "0a04a13ba11afecc81b25860dcf26d8018c8ced59467501b33ed02eb849fdd46",
        )

    def test_study_inputs(self):
        expected = {
            "cases.jsonl": "167f42905eaef207f77c42b7f6289c98ab85a7706d7159e61d82b40d412c6bc1",
            "assessment.md": "806ca1214659c425c872708ecbfb38e74e2f7ec612989bb28b3cec8606b447a7",
            "control.md": "c0b9e571fa7dcf5afb7b7ff0c4f035b187175dadb2410b142cf5ad18465d6afe",
            "treatment.md": "cf77cf61f337230bd0afc0ebf6e76fb67e6df1c76eaa4bcde53465d90e718457",
            "experiment.yaml": "6e35d9e0d4731c1678b483759ae04de815455f2b80b4190d9e33732493f18da0",
        }
        for name, digest in expected.items():
            data = (STUDY / name).read_bytes()
            self.assertEqual(hashlib.sha256(data).hexdigest(), digest, name)
