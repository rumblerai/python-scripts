import subprocess
import sys
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "hello.py"


class HelloTests(unittest.TestCase):
    def test_default_greeting(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPT)], check=True, capture_output=True, text=True
        )
        self.assertEqual(result.stdout, "Hello world!\n")

    def test_named_greeting(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "Ada Lovelace"],
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.stdout, "Hello Ada Lovelace!\n")
