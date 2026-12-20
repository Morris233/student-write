import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "skills/student-write/scripts/count_chinese_text.py"


def run_counter(*args, data=None):
    return subprocess.run([sys.executable, str(SCRIPT), *args], input=data,
                          capture_output=True, check=False)


class CountTextTests(unittest.TestCase):
    def test_stdin_counts_han_including_supplementary_and_compatibility(self):
        data = "汉𠀀〇﨑 A12é、3.0\r\n　🙂".encode()
        result = run_counter("--json", data=data)
        self.assertEqual(result.returncode, 0)
        self.assertEqual(json.loads(result.stdout),
                         {"han": 4, "non_whitespace": 13, "mixed_units": 7})

    def test_utf8_bom_is_ignored_for_files(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.txt"
            path.write_bytes("　 中".encode("utf-8-sig"))
            result = run_counter(str(path))
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout.splitlines(),
                         [b"han: 1", b"non_whitespace: 1", b"mixed_units: 1"])

    def test_empty_and_invalid_input(self):
        result = run_counter("--json", data=b"")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(json.loads(result.stdout),
                         {"han": 0, "non_whitespace": 0, "mixed_units": 0})
        result = run_counter("--json", data=b"\xff")
        self.assertEqual(result.returncode, 2)
        self.assertFalse(result.stdout)
        self.assertIn(b"utf-8", result.stderr)

    def test_section_limits_are_inclusive_and_independent(self):
        data = "甲乙\r\n --- \r\n甲乙丙\r\n---\r\n甲\r\n---\r\n甲乙丙丁".encode("utf-8-sig")
        result = run_counter("--sections", "--expect", "4", "--min", "2", "--max", "3",
                             "--json", data=data)
        self.assertEqual(result.returncode, 1)
        report = json.loads(result.stdout)
        self.assertFalse(report["ok"])
        self.assertEqual([(a["number"], a["han"], a["status"]) for a in report["answers"]],
                         [(1, 2, "ok"), (2, 3, "ok"), (3, 1, "short"), (4, 4, "long")])

    def test_missing_and_blank_answers_are_reported(self):
        result = run_counter("--sections", "--expect", "3", data=b"A\n---\nB")
        self.assertEqual(result.returncode, 1)
        self.assertIn(b"expected 3 answers, found 2", result.stdout)
        result = run_counter("--sections", "--json", data=b"A\n---\n---\nB")
        self.assertEqual(result.returncode, 1)
        self.assertEqual(json.loads(result.stdout)["answers"][1]["status"], "empty")

    def test_single_and_mixed_metrics(self):
        for metric, limit in [("han", 1), ("mixed_units", 2), ("non_whitespace", 5)]:
            with self.subTest(metric=metric):
                result = run_counter("--metric", metric, "--min", str(limit), "--max",
                                     str(limit), "--json", data="中 A12！".encode())
                self.assertEqual(result.returncode, 0)
                self.assertTrue(json.loads(result.stdout)["ok"])
        self.assertEqual(run_counter("--max", "0", data="甲".encode()).returncode, 1)

    def test_inline_dashes_do_not_split_answers(self):
        result = run_counter("--sections", "--expect", "2", "--min", "1",
                             data="甲---乙\n---\n丙".encode())
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout.splitlines(), [b"#1 han: 2 (ok)", b"#2 han: 1 (ok)"])

    def test_invalid_checks(self):
        for flags in [("--expect", "2"), ("--sections", "--expect", "0"),
                      ("--min", "-1"), ("--max", "-1"), ("--min", "2", "--max", "1")]:
            with self.subTest(flags=flags):
                self.assertEqual(run_counter(*flags, data=b"").returncode, 2)
