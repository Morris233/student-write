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
