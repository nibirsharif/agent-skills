"""Tests for skills/write-spec/scripts/split.py, and for what trace.py reads from a features.md: whether a
document is too large for one spec, the faults of a split, and the rows a feature's file is checked against."""

import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "skills" / "write-spec" / "scripts"
spec = importlib.util.spec_from_file_location("write_spec_split", SCRIPTS / "split.py")
split = importlib.util.module_from_spec(spec)
spec.loader.exec_module(split)
trace = split.trace


def document(rows):
    """A product document whose requirement rows are `PL-<n>`, n from 1 to rows."""
    lines = ["# Lockers", "", "| ID | Requirement |", "|----|-------------|"]
    lines += [f"| PL-{n} | The locker does thing {n}. |" for n in range(1, rows + 1)]
    return "\n".join(lines) + "\n"


SPLIT = """`docs/lockers.md` holds 9 statements, too many for one spec. Proposed features, in build order:

- `foundation`: PL-1, PL-2. Sign-in and the rule that a resident sees only their own parcels.
- `drop-off`: PL-3 to PL-5. A courier leaves a parcel in a compartment. Needs `foundation`.
- `pickup`: PL-6 to PL-8. A resident opens a compartment with a code. Needs `foundation`, `drop-off`.

In no feature: PL-9.

Which feature should I write first, or what should change in the split?
"""


def faults(text, rows=9):
    return split.check(document(rows), text)[0]


class Size(unittest.TestCase):
    def test_at_most_the_limit_is_one_spec(self):
        self.assertEqual(split.size(document(split.LIMIT)), f"one {split.LIMIT}")

    def test_more_than_the_limit_is_a_split(self):
        self.assertEqual(split.size(document(split.LIMIT + 1)), f"split {split.LIMIT + 1}")

    def test_a_document_with_no_labels_is_left_to_the_agent(self):
        self.assertEqual(split.size("# Notes\n\nThe locker opens with a code.\n"), "unlabelled")


class Check(unittest.TestCase):
    def test_every_row_in_one_feature_or_in_none(self):
        self.assertEqual(split.check(document(9), SPLIT), ([], 9, 3, 1))

    def test_a_row_no_line_takes(self):
        text = SPLIT.replace("In no feature: PL-9.", "In no feature: none.")
        self.assertEqual(faults(text), ["UNASSIGNED PL-9: The locker does thing 9."])

    def test_a_row_in_two_features(self):
        text = SPLIT.replace("PL-6 to PL-8", "PL-5 to PL-8")
        self.assertEqual(faults(text), ["TWICE PL-5: drop-off, pickup"])

    def test_a_row_in_a_feature_and_in_none(self):
        text = SPLIT.replace("In no feature: PL-9.", "In no feature: PL-8, PL-9.")
        self.assertEqual(faults(text), ["TWICE PL-8: pickup, In no feature"])

    def test_a_label_the_document_does_not_hold(self):
        text = SPLIT.replace("In no feature: PL-9.", "In no feature: PL-9, PL-12.")
        self.assertEqual(faults(text), ["UNKNOWN PL-12: In no feature"])

    def test_a_feature_named_on_two_lines(self):
        text = SPLIT.replace("- `pickup`: PL-6 to PL-8.", "- `drop-off`: PL-6 to PL-8.")
        self.assertEqual(faults(text), ["NAME drop-off: named on two lines"])

    def test_a_label_in_what_a_feature_delivers_is_not_one_of_its_rows(self):
        text = SPLIT.replace("A courier leaves a parcel in a compartment.", "A courier leaves a parcel, as PL-9 says.")
        self.assertEqual(faults(text), [])

    def test_a_label_with_a_dot_stays_whole(self):
        doc = "\n".join(f"- FR-2.{n}: The gateway does thing {n}." for n in range(1, 4)) + "\n"
        text = "- `gateway`: FR-2.1, FR-2.2. Readings reach the service.\n\nIn no feature: FR-2.3.\n"
        self.assertEqual(split.check(doc, text), ([], 3, 1, 1))


class View(unittest.TestCase):
    """split.py DOCUMENT SPLIT FEATURE prints the document as one feature reads it."""

    def test_the_other_features_statements_are_left_out(self):
        text = split.view(document(9), SPLIT, "drop-off")
        self.assertEqual(text.splitlines(), [
            "# Lockers", "", "| ID | Requirement |", "|----|-------------|",
            "[2 statements of other features left out]",
            "| PL-3 | The locker does thing 3. |", "| PL-4 | The locker does thing 4. |", "| PL-5 | The locker does thing 5. |",
            "[4 statements of other features left out]"])

    def test_a_statement_the_split_gives_to_nothing_stays(self):
        text = split.view(document(10), SPLIT, "pickup")
        self.assertIn("| PL-10 | The locker does thing 10. |", text)
        self.assertNotIn("PL-9 ", text)

    def test_a_feature_the_split_does_not_list(self):
        self.assertIsNone(split.view(document(9), SPLIT, "returns"))


class Script(unittest.TestCase):
    def run_script(self, *args, stdin=""):
        return subprocess.run([sys.executable, str(SCRIPTS / "split.py"), *args], input=stdin,
                              capture_output=True, text=True)

    def test_prints_the_size_of_a_document(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "lockers.md"
            path.write_text(document(split.LIMIT + 5))
            out = self.run_script(str(path))
        self.assertEqual((out.returncode, out.stdout), (0, f"split {split.LIMIT + 5}\n"))

    def test_checks_a_split_from_standard_input(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "lockers.md"
            path.write_text(document(9))
            good = self.run_script(str(path), "-", stdin=SPLIT)
            bad = self.run_script(str(path), "-", stdin=SPLIT.replace("PL-3 to PL-5", "PL-3, PL-4"))
        self.assertEqual((good.returncode, good.stdout), (0, "9 labelled statements, 3 features, 1 in no feature, 0 to fix\n"))
        self.assertEqual(bad.returncode, 1)
        self.assertEqual(bad.stdout.splitlines()[0], "UNASSIGNED PL-5: The locker does thing 5.")

    def test_prints_the_view_of_a_feature(self):
        with tempfile.TemporaryDirectory() as tmp:
            path, index = Path(tmp) / "lockers.md", Path(tmp) / "features.md"
            path.write_text(document(9))
            index.write_text(SPLIT)
            good = self.run_script(str(path), str(index), "pickup")
            bad = self.run_script(str(path), str(index), "returns")
        self.assertEqual(good.returncode, 0)
        self.assertIn("| PL-6 | The locker does thing 6. |", good.stdout)
        self.assertNotIn("PL-3", good.stdout)
        self.assertEqual((bad.returncode, bad.stdout), (1, ""))

    def test_usage_error(self):
        self.assertEqual(self.run_script().returncode, 2)


class TraceOfOneFeature(unittest.TestCase):
    """trace.py checks a feature's file against the rows features.md gives that feature."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "docs" / "drop-off").mkdir(parents=True)
        self.document = self.root / "docs" / "lockers.md"
        self.document.write_text(document(9))
        self.file = self.root / "docs" / "drop-off" / "requirements.md"

    def run_trace(self):
        return subprocess.run([sys.executable, str(SCRIPTS / "trace.py"), str(self.document), str(self.file)],
                              capture_output=True, text=True)

    def test_only_the_features_own_rows_are_checked(self):
        (self.root / "docs" / "features.md").write_text(SPLIT)
        self.file.write_text("FR-001: The locker shall do thing 3. <!-- Source: PL-3, PL-4 -->\n")
        out = self.run_trace()
        self.assertEqual(out.returncode, 1)
        self.assertEqual(out.stdout.splitlines(), [
            "MISSING PL-5: The locker does thing 5.",
            f"3 labelled statements of `drop-off`, 1 named nowhere in {self.file}"])

    def test_without_a_features_file_every_row_is_checked(self):
        self.file.write_text("FR-001: The locker shall do thing 3. <!-- Source: PL-3 to PL-5 -->\n")
        self.assertIn("9 labelled statements, 6 named nowhere", self.run_trace().stdout)

    def test_a_feature_the_file_does_not_list_is_checked_against_every_row(self):
        (self.root / "docs" / "features.md").write_text(SPLIT.replace("`drop-off`", "`delivery`"))
        self.file.write_text("FR-001: The locker shall do thing 3. <!-- Source: PL-3 to PL-5 -->\n")
        self.assertIn("9 labelled statements, 6 named nowhere", self.run_trace().stdout)

    def test_a_requirement_of_another_feature_is_not_a_row_of_the_document(self):
        rows = "\n".join(f"- NFR-{n}: The locker does thing {n}." for n in range(1, 4)) + "\n"
        file = ("NFR-001: The locker shall do thing 1. <!-- Source: NFR-1, NFR-2 -->\n\n"
                "NFR-002: The kiosk shall meet foundation/NFR-003. <!-- Source: foundation/NFR-003 -->\n")
        self.assertEqual(trace.missing(rows, file), (3, [("NFR-3", "The locker does thing 3.")]))

    def test_features_reads_the_rows_of_each_line(self):
        found, none = trace.features(SPLIT)
        self.assertEqual({name: len(keys) for name, keys in found.items()}, {"foundation": 2, "drop-off": 3, "pickup": 3})
        self.assertEqual(none, {("PL", (9,))})


if __name__ == "__main__":
    unittest.main()
