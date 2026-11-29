"""Tests for skills/write-spec/scripts/trace.py: which lines of an input are labelled statements, what names
a label in a requirements file, and what the script prints."""

import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "skills" / "write-spec" / "scripts" / "trace.py"
spec = importlib.util.spec_from_file_location("write_spec_trace", SCRIPT)
trace = importlib.util.module_from_spec(spec)
spec.loader.exec_module(trace)

DOCUMENT = """# Lockers: product requirements

## 4. Decisions

| # | Decision |
|---|----------|
| D1 | Announced parcels only. |
| D2 | The code is 6 digits. |
| D3 | One pickup time for all. |

## 5. Requirements

### A. Drop-off

| ID | Requirement | Pri | Rel |
|----|-------------|-----|-----|
| PL-A1 | Scan-to-open for announced parcels | P0 | 1 |
| PL-A2 | Door-open alarm after 60 seconds | P0 | 1 |
| PL-A3 | Oversize parcels go to the front desk | P2 | 2 |

### B. Pickup

- **PL-B1:** A valid code opens the compartment.
- PL-B2 - Weekly email digest
- Phase 1: the pilot. Phase 2: the general release.

PL-B10. Refrigerated compartments.

The text names PL-B11 in a sentence, which is not a statement of its own.
"""


def labels(document=DOCUMENT):
    return [label for label, _ in trace.statements(document).values()]


def missing(file_text, document=DOCUMENT):
    return [label for label, _ in trace.missing(document, file_text)[1]]


class Statements(unittest.TestCase):
    def test_rows_list_items_and_lines_that_start_with_a_label(self):
        self.assertEqual(labels(), ["PL-A1", "PL-A2", "PL-A3", "PL-B1", "PL-B2", "PL-B10"])

    def test_the_statement_is_the_first_cell_after_the_label(self):
        found = trace.statements(DOCUMENT)
        self.assertEqual(found[("PLA", (1,))], ("PL-A1", "Scan-to-open for announced parcels"))
        self.assertEqual(found[("PLB", (1,))][1], "A valid code opens the compartment.")

    def test_one_letter_and_a_number_is_not_a_label(self):
        self.assertNotIn("D1", labels())

    def test_a_word_and_a_number_with_a_space_is_not_a_label(self):
        self.assertEqual(labels("- Phase 1: a\n- Phase 2: b\n- Phase 3: c\n- Step 4: d\n"), [])

    def test_a_kind_of_label_needs_three_statements(self):
        self.assertEqual(labels("- US1: a\n- US2: b\n- REQ-1: c\n- REQ-2: d\n- REQ-3: e\n"), ["REQ-1", "REQ-2", "REQ-3"])

    def test_numbers_with_parts_and_other_spellings(self):
        document = "- FR-1.1: a\n- FR-1.2: b\n- FR-2.1: c\n| REQ_07 | d |\n| REQ_08 | e |\n| REQ_09 | f |\n"
        self.assertEqual(labels(document), ["FR-1.1", "FR-1.2", "FR-2.1", "REQ_07", "REQ_08", "REQ_09"])

    def test_a_document_without_labels_has_no_statements(self):
        self.assertEqual(labels("# Notes\n\n1. First.\n2. Second.\n\n| 1 | Pilot |\n| 2 | General |\n"), [])


class Missing(unittest.TestCase):
    def test_a_source_comment_names_a_label(self):
        file_text = "FR-001: The locker controller shall open a compartment. <!-- Source: PL-A1, PL-A2 -->\n"
        self.assertEqual(missing(file_text), ["PL-A3", "PL-B1", "PL-B2", "PL-B10"])

    def test_a_range_names_every_label_in_it(self):
        self.assertEqual(missing("Q-001: Which system? <!-- Source: PL-A1 to PL-A3; PL-B1–PL-B2 -->\n"), ["PL-B10"])

    def test_a_line_outside_the_requirements_names_a_label(self):
        self.assertNotIn("PL-B10", missing("### Out of Scope\n\n- Refrigerated compartments (PL-B10): release 3\n"))

    def test_another_spelling_names_the_same_label(self):
        self.assertNotIn("PL-A1", missing("FR-001: x <!-- Source: row PLA1 -->\n"))
        self.assertNotIn("PL-A1", missing("FR-001: x <!-- Source: pl-a01 -->\n"))

    def test_a_longer_label_does_not_name_a_shorter_one(self):
        self.assertIn("PL-B1", missing("FR-001: x <!-- Source: PL-B10 -->\n"))

    def test_a_label_like_the_files_own_ids_is_named_only_by_a_source(self):
        document = "- FR-1: a\n- FR-2: b\n- FR-3: c\n- FR-4: d\n"
        file_text = ("FR-001: The app shall a. <!-- Source: FR-1 -->\n\n"
                     "FR-002: The app shall b. <!-- Source: answer to Q-001 -->\n\n"
                     "Q-002: What then? <!-- Source: coverage gap in FR-003 -->\n\n"
                     "Q-003: What else? <!-- Source: FR-4; answers to Q-001 and Q-002 -->\n")
        # The file's own FR-002 and FR-003 are not the document's FR-2 and FR-3.
        self.assertEqual(missing(file_text, document), ["FR-2", "FR-3"])


class CommandLine(unittest.TestCase):
    def run_script(self, document, file_text):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "doc.md").write_text(document)
            (Path(tmp) / "requirements.md").write_text(file_text)
            return subprocess.run([sys.executable, str(SCRIPT), "doc.md", "requirements.md"], cwd=tmp,
                                  capture_output=True, text=True)

    def test_missing_labels_are_printed_and_exit_1(self):
        done = self.run_script(DOCUMENT, "FR-001: x <!-- Source: PL-A1 to PL-A3, PL-B1, PL-B10 -->\n")
        self.assertEqual(done.returncode, 1)
        self.assertEqual(done.stdout.splitlines(), [
            "MISSING PL-B2: Weekly email digest",
            "6 labelled statements, 1 named nowhere in requirements.md",
        ])

    def test_nothing_missing_exits_0(self):
        done = self.run_script(DOCUMENT, "Q-001: x <!-- Source: PL-A1 to PL-A3, PL-B1, PL-B2, PL-B10 -->\n")
        self.assertEqual((done.returncode, done.stdout), (0, "6 labelled statements, 0 named nowhere in requirements.md\n"))

    def test_no_labelled_statements_exits_0(self):
        done = self.run_script("# Notes\n\nA statement.\n", "FR-001: x\n")
        self.assertEqual((done.returncode, done.stdout), (0, "No labelled statements.\n"))

    def test_wrong_arguments_exit_2(self):
        done = subprocess.run([sys.executable, str(SCRIPT), "one"], capture_output=True, text=True)
        self.assertEqual(done.returncode, 2)
        self.assertIn("Usage:", done.stderr)

    def test_the_benchmark_document_has_the_statements_its_reference_counts(self):
        benchmark = ROOT / "evals" / "write-spec" / "benchmark" / "dev-parcel-lockers"
        total, _ = trace.missing((benchmark / "project" / "docs" / "product-requirements.md").read_text(), "")
        self.assertIn(f"Statements: {total} ", (benchmark / "reference.md").read_text())


if __name__ == "__main__":
    unittest.main()
