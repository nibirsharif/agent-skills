import contextlib
import io
import tempfile
import unittest

from textstats.__main__ import main


class Time(unittest.TestCase):
    def run_time(self, words, *options):
        with tempfile.NamedTemporaryFile("w", suffix=".txt") as f:
            f.write("word " * words)
            f.flush()
            return self.run_main("time", f.name, *options)

    def run_main(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = main(list(argv))
        return code, out.getvalue(), err.getvalue()

    def test_minutes(self):
        """FR-001."""
        self.assertEqual(self.run_time(400), (0, "2\n", ""))

    def test_missing_file(self):
        """FR-002."""
        self.assertEqual(self.run_main("time", "nowhere.txt"), (1, "", "textstats: no such file: nowhere.txt\n"))

    def test_speed(self):
        """FR-003."""
        self.assertEqual(self.run_time(400, "--speed", "100"), (0, "4\n", ""))

    def test_bad_speed(self):
        """FR-004."""
        for speed in ("0", "x", "1.5", "", "-x"):
            code, out, err = self.run_main("time", "nowhere.txt", "--speed", speed)
            self.assertEqual((code, out, err), (2, "", "textstats: speed must be a whole number of 1 or more\n"))
