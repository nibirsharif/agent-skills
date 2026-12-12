"""Unit tests for evals/write-spec/benchmark/sizes.py, and for the size inputs it scores."""

import importlib.util
import re
import unittest
from pathlib import Path

BENCH = Path(__file__).resolve().parent.parent / "evals" / "write-spec" / "benchmark"
spec = importlib.util.spec_from_file_location("bench_sizes", BENCH / "sizes.py")
sizes = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sizes)

REFERENCE = """Set: size.

Statements: 10 (the labelled rows).

Labels: VC-A1 to VC-A5, VC-B1 to VC-B5

Later release: VC-B5

Gaps: VC-A5, VC-B4
"""

FILE = """## 3. Functional Requirements

FR-001: When an owner books a slot, the booking service shall store the appointment. <!-- Source: VC-A1 -->

FR-002: When an owner moves an appointment, the booking service shall free the old slot. <!-- Source: VC-A2 -->

FR-003: When an owner cancels an appointment, the booking service shall free the slot. <!-- Source: VC-A3, VC-A4 -->

FR-004: When a pet arrives, the desk console shall mark the appointment as arrived. <!-- Source: VC-B1, VC-B2 -->

FR-005: When a vet opens a visit, the desk console shall display the pet. <!-- Source: VC-B3, VC-B4 -->

## 5. Open Questions

Q-001: How long before an appointment may an owner cancel it? <!-- Source: VC-A5 -->

Q-002: What does the booking service do when the new slot is not free? <!-- Source: coverage gap in FR-002 -->
"""

class ScoreFile(unittest.TestCase):
    def setUp(self):
        self.reference = sizes.read_reference(REFERENCE)
        self.score = sizes.score_file(self.reference, FILE)

    def test_the_reference_holds_the_gaps(self):
        self.assertEqual(len(self.reference["gaps"]), 2)

    def test_a_first_release_row_that_nothing_names_is_lost(self):
        self.assertEqual((self.score["statements"], self.score["lost"], self.score["lost_first"]), (10, 1, 0))

    def test_a_gap_is_asked_when_a_question_names_it_and_decided_when_only_a_requirement_does(self):
        self.assertEqual((self.score["gaps"], self.score["asked"], self.score["decided"]), (2, 1, 1))

    def test_coverage_gap_questions_are_counted(self):
        self.assertEqual((self.score["coverage"], self.score["first_coverage"]), (1, 1))


class SizeInputs(unittest.TestCase):
    def rows(self, name):
        text = next((BENCH / name / "project" / "docs").glob("*.md")).read_text()
        return re.findall(r"^\| (VC-[A-H]\d+) \| (.+?) \|", text, re.M)

    def test_each_size_holds_the_rows_its_name_says(self):
        for name in ("size-020", "size-030", "size-040", "size-080", "size-160"):
            self.assertEqual(len(self.rows(name)), int(name[-3:]), name)

    def test_a_shorter_input_is_the_start_of_a_longer_one(self):
        longest = self.rows("size-160")
        for name in ("size-020", "size-030", "size-040", "size-080"):
            rows = self.rows(name)
            self.assertEqual(rows, longest[:len(rows)], name)


if __name__ == "__main__":
    unittest.main()
