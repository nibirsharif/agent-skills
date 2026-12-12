"""Tests for evals/write-spec/benchmark/lost.py, which counts the labelled statements a saved file leaves out,
for the files bench.py keeps for it, and that every reference with a `Labels:` line can be read."""

import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

EVALS = Path(__file__).resolve().parent.parent / "evals"
BENCHMARK = EVALS / "write-spec" / "benchmark"

sys.path.insert(0, str(EVALS))
import bench  # noqa: E402

spec = importlib.util.spec_from_file_location("lost", BENCHMARK / "lost.py")
lost = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lost)

REFERENCE = """Set: dev.

Statements: 12 (the rows).

Labels: PL-01 to PL-12

Later release: PL-08, PL-12

Area: PL-01 (PL-02 to PL-04)

Area: PL-09 (PL-10, PL-11)
"""

FILE = """## 2. Scope

### Out of Scope

- Cold compartments (PL-12, release 3)

## 3. Functional Requirements

FR-001: The courier app shall display the route. <!-- Source: PL-02 -->

FR-002: The locker controller shall open a compartment. <!-- Source: PL-03 to PL-04; PL-06 - 72 hours -->

FR-003: Withdrawn. <!-- Source: PL-05 -->

## 5. Open Questions

Q-001: Which releases does this file cover? <!-- Source: the Release column, PL-08 -->

Q-002: Closed. Who is told? Answer: the courier. <!-- Source: PL-07; coverage gap in FR-002 -->
"""


class Lost(unittest.TestCase):
    def setUp(self):
        self.reference = lost.read_reference(REFERENCE)

    def kinds(self, file_text, reply=""):
        counted = lost.count(self.reference, file_text, reply)
        return {self.reference["labels"][n]: kind for n, kind in counted["kinds"].items()}

    def test_reference_lists_labels_later_rows_and_areas(self):
        self.assertEqual(list(self.reference["labels"].values())[:2] + list(self.reference["labels"].values())[-1:],
                         ["PL-01", "PL-02", "PL-12"])
        self.assertEqual(self.reference["later"], {("PL-", 8), ("PL-", 12)})
        self.assertEqual(self.reference["areas"], {("PL-", 1): {("PL-", 2), ("PL-", 3), ("PL-", 4)},
                                                   ("PL-", 9): {("PL-", 10), ("PL-", 11)}})

    def test_labels_with_a_letter_before_the_number_and_their_ranges(self):
        reference = lost.read_reference("Labels: FR-A1 to FR-A3, FR-B1, FR-B10\n\nLater release: FR-B10\n\nArea: FR-A1 (FR-A2 to FR-A3)\n")
        self.assertEqual(list(reference["labels"].values()), ["FR-A1", "FR-A2", "FR-A3", "FR-B1", "FR-B10"])
        file_text = "FR-001: The app shall x. <!-- Source: FR-A2–FR-A3 -->\n\nFR-010: The app shall y. <!-- Source: answer to Q-001 -->\n"
        kinds = lost.count(reference, file_text)["kinds"]
        # The file's own FR-001 and FR-010 are not the input's FR-B1 and FR-B10.
        self.assertEqual(list(kinds.values()), ["area", "requirement", "requirement", "lost", "lost"])

    def test_reference_needs_labels_and_marks_only_its_labels(self):
        with self.assertRaises(ValueError):
            lost.read_reference("Set: dev.\n")
        with self.assertRaises(ValueError):
            lost.read_reference("Labels: PL-01 to PL-03\n\nLater release: PL-04\n")

    def test_each_statement_is_counted_once_by_where_it_is_named(self):
        kinds = self.kinds(FILE)
        self.assertEqual([kinds[f"PL-{n:02d}"] for n in (2, 3, 4, 6)], ["requirement"] * 4)
        self.assertEqual((kinds["PL-08"], kinds["PL-07"]), ("question", "question"))
        self.assertEqual(kinds["PL-12"], "stated")

    def test_a_withdrawn_requirement_names_nothing(self):
        self.assertEqual(self.kinds(FILE)["PL-05"], "lost")

    def test_a_number_after_a_dash_is_not_the_end_of_a_range(self):
        # `PL-06 - 72 hours` names PL-06 only.
        self.assertEqual(self.kinds(FILE)["PL-10"], "lost")

    def test_an_area_row_is_covered_by_a_detail_row_and_lost_without_one(self):
        kinds = self.kinds(FILE)
        self.assertEqual((kinds["PL-01"], kinds["PL-09"]), ("area", "lost"))

    def test_the_reply_can_state_a_row(self):
        self.assertEqual(self.kinds(FILE, "Left out: PL-10 and PL-11, which PL-09 repeats.")["PL-11"], "stated")

    def test_the_row_counts_what_is_lost_by_release(self):
        cells = [c.strip() for c in lost.row("x", self.reference, lost.count(self.reference, FILE)).strip("|").split("|")]
        # 12 statements, 2 written requirements, 2 questions; 4, 2, 1, 1; 4 lost, all of the first release.
        self.assertEqual(cells[1:10], ["12", "2", "2", "4", "2", "1", "1", "4", "4"])
        self.assertEqual(cells[10], "PL-05, PL-09, PL-10, PL-11")

    def test_every_reference_with_labels_can_be_read(self):
        references = [p for p in sorted(BENCHMARK.glob("*/reference.md")) if "\nLabels: " in p.read_text()]
        self.assertTrue(references)
        for path in references:
            with self.subTest(input=path.parent.name):
                reference = lost.read_reference(path.read_text())
                stated = lost.re.search(r"^Statements: (\d+)", path.read_text(), lost.re.M)
                self.assertEqual(len(reference["labels"]), int(stated.group(1)))
                # the size set starts at one area of 20 rows; every other labelled input is a large one
                if not path.read_text().startswith("Set: size."):
                    self.assertGreaterEqual(len(reference["labels"]), 40)


class Keep(unittest.TestCase):
    def test_kept_files_keep_their_paths_and_replace_an_earlier_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            work, into = Path(tmp) / "work", Path(tmp) / "reply.files"
            (work / "docs" / "specs" / "lockers").mkdir(parents=True)
            (work / "docs" / "specs" / "lockers" / "requirements.md").write_text("FR-001: x\n")
            (work / "docs" / "notes.md").write_text("no\n")
            (into / "old").mkdir(parents=True)
            bench.keep(work, ["docs/specs/*/requirements.md"], into)
            self.assertEqual([str(p.relative_to(into)) for p in into.rglob("*") if p.is_file()],
                             ["docs/specs/lockers/requirements.md"])

    def test_no_pattern_keeps_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            bench.keep(Path(tmp), [], Path(tmp) / "reply.files")
            self.assertFalse((Path(tmp) / "reply.files").exists())


if __name__ == "__main__":
    unittest.main()
