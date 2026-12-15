import os
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

import main

EXPECTED = "Sorry, missed the 9 AM call. Plumber had me hold a pipe at 8:58; at 9:40 he asked why I still was."
HERE = os.path.dirname(os.path.abspath(__file__))


def run_main(env_extra):
    env = {k: v for k, v in os.environ.items() if k not in ("ENTRY_OUTPUT", "MAKEFUN_OUTPUT_DIR")}
    env.update(env_extra)
    return subprocess.run(
        [sys.executable, "-P", "-s", os.path.join(HERE, "main.py")],
        cwd="/", env=env, capture_output=True, text=True, check=True,
    )


class TestEntry(unittest.TestCase):
    def test_exact_line(self):
        self.assertEqual(main.LINE, EXPECTED)

    def test_length(self):
        self.assertEqual(len(main.LINE), 98)
        self.assertLessEqual(len(main.LINE), 110)
        self.assertGreaterEqual(len(main.LINE), 1)

    def test_single_line(self):
        self.assertNotIn("\n", main.LINE)
        self.assertNotIn("\r", main.LINE)
        self.assertEqual(main.LINE, main.LINE.strip())

    def test_anchor(self):
        self.assertIn("9 AM call", main.LINE)

    def test_validate_rejects_bad(self):
        for bad in ("", "x" * 121, "a\nb 9 AM call", "no anchor here", " 9 AM call"):
            with self.assertRaises(ValueError):
                main.validate(bad)

    def test_entry_output_byte_identical(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "entry.txt")
            proc = run_main({"ENTRY_OUTPUT": path})
            with open(path, "rb") as f:
                data = f.read()
            self.assertEqual(data, EXPECTED.encode("utf-8"))
            self.assertFalse(data.endswith(b"\n"))
            self.assertEqual(proc.stdout.strip(), EXPECTED)

    def test_output_dir_fallback(self):
        with tempfile.TemporaryDirectory() as d:
            run_main({"MAKEFUN_OUTPUT_DIR": d})
            with open(os.path.join(d, "entry.txt"), "rb") as f:
                self.assertEqual(f.read(), EXPECTED.encode("utf-8"))

    def test_default_path(self):
        env = {k: v for k, v in os.environ.items() if k not in ("ENTRY_OUTPUT", "MAKEFUN_OUTPUT_DIR")}
        with mock.patch.dict(os.environ, env, clear=True):
            self.assertEqual(main.output_path(), "/output/entry.txt")


if __name__ == "__main__":
    unittest.main()
