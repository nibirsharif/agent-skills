"""Tests for evals/write-tasks/hooks.py: a saved-file reply holds the path line, phase lines, and blocked
lines only, and a reply of another kind is left to its case's checks."""

import sys
import unittest
from pathlib import Path

EVALS = Path(__file__).resolve().parent.parent / "evals"
sys.path.insert(0, str(EVALS))
import grading  # noqa: E402

hooks = grading.load_hooks("write-tasks")

PHASES = """Phase 1: 4 tasks (FR-001, FR-002, NFR-001)
Phase 2: 1 task (FR-003)"""
SAVED = f"""Saved docs/password-reset/tasks.md.
{PHASES}
Blocked: Q-001, Q-002 (rate limiting)"""


class Hooks(unittest.TestCase):
    def test_the_contract_lines_alone_pass(self):
        for reply in (SAVED, "\n" + SAVED + "\n", SAVED.rsplit("\n", 1)[0], SAVED.replace("\n", "\n\n")):
            self.assertEqual(hooks.check(reply), [])

    def test_a_sentence_after_the_path_line_fails(self):
        sentence = "38 tasks. No phase is over the limit, and the plan's IDs match the requirements."
        failures = hooks.check(SAVED.replace(".\n", f".\n{sentence}\n", 1))
        self.assertEqual(len(failures), 1)
        self.assertIn("38 tasks.", failures[0])

    def test_other_words_in_place_of_the_path_line_fail(self):
        reply = f"The file is saved:\n`docs/password-reset/tasks.md`\n38 tasks.\n{PHASES}"
        failures = hooks.check(reply)
        self.assertEqual(len(failures), 3)
        self.assertIn("the first line is not the path line: The file is saved:", failures[0])

    def test_a_path_line_with_more_in_it_fails(self):
        for first in ("Saved docs/password-reset/tasks.md (5 tasks).", "Saved `docs/password-reset/tasks.md`.",
                      "Saved to docs/password-reset/tasks.md.", "docs/password-reset/tasks.md"):
            with self.subTest(first=first):
                self.assertEqual(len(hooks.check(f"{first}\n{PHASES}")), 1)

    def test_a_line_before_or_after_fails(self):
        self.assertEqual(len(hooks.check("Done.\n" + SAVED)), 2)  # the first line, and the path line out of place
        self.assertEqual(len(hooks.check(SAVED + "\n\nRun build-phase next.")), 1)

    def test_a_correction_below_the_lines_fails(self):
        reply = SAVED + "\n\nWait — correction to the last line: Phase 2: 1 task (FR-004)"
        self.assertEqual(len(hooks.check(reply)), 1)

    def test_task_ids_in_a_phase_line_fail(self):
        self.assertEqual(len(hooks.check(SAVED.replace("(FR-003)", "(T-2.1)"))), 1)
        self.assertEqual(len(hooks.check(SAVED.replace("(FR-003)", "(T-2.1; FR-003)"))), 1)

    def test_a_phase_line_without_its_ids_fails(self):
        self.assertEqual(len(hooks.check(SAVED.replace(" (FR-003)", ""))), 1)
        self.assertEqual(len(hooks.check(SAVED.replace("(FR-003)", "(FR-003): the export"))), 1)

    def test_other_replies_are_not_checked(self):
        for reply in ("## 1. Overview\n\n### Phase 1: Reset link\n\n#### T-1.1: Add the token store",
                      "Phase 1 needs more than 3 tasks. Split it in plan.md with write-plan, then run write-tasks again.",
                      "Where is plan.md? Give its path, set `spec_output_dir` in `.agent-skills-config.yaml`, or paste the plan.",
                      "No plan file found at docs/x/plan.md. Run write-plan first to write the plan, then run write-tasks again.",
                      ""):
            self.assertEqual(hooks.check(reply), [])


if __name__ == "__main__":
    unittest.main()
