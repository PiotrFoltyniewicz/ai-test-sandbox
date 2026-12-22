import json
import subprocess
import sys
import unittest
from pathlib import Path

from app import count_text


class TextStatsTests(unittest.TestCase):
    def test_empty_text(self):
        self.assertEqual(count_text(""), {"characters": 0, "words": 0, "lines": 0})

    def test_whitespace_is_not_a_word(self):
        self.assertEqual(count_text(" \t "), {"characters": 3, "words": 0, "lines": 1})

    def test_blank_line_and_final_newline(self):
        text = "a\r\n\r\nb\r\n"
        self.assertEqual(count_text(text), {"characters": 8, "words": 2, "lines": 3})

    def test_cli_prints_json(self):
        app = Path(__file__).resolve().parents[1] / "app.py"
        result = subprocess.run(
            [sys.executable, str(app), "Żółw  śpi."],
            capture_output=True, text=True, check=True,
        )
        self.assertEqual(json.loads(result.stdout), {"characters": 10, "words": 2, "lines": 1})
