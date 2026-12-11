"""Tests for evals/write-plan/benchmark/copied.py, which counts the Verify lines of a plan that repeat their
requirement, and that the large input it was written for can be read."""

import importlib.util
import json
import unittest
from pathlib import Path

BENCHMARK = Path(__file__).resolve().parent.parent / "evals" / "write-plan" / "benchmark"

spec = importlib.util.spec_from_file_location("copied", BENCHMARK / "copied.py")
copied = importlib.util.module_from_spec(spec)
spec.loader.exec_module(copied)

REQUIREMENTS = """## 3. Functional Requirements

FR-001: When a user requests a reset, the mailer shall send one email with a link. <!-- Source: "reset" -->

FR-002: If a user opens a link more than 15 minutes after the mailer sent the link, then the auth service shall reject the link. <!-- Source: "links expire" -->

FR-003: Withdrawn.

FR-004: Withdrawn. Moved to NFR-001.

FR-005: When a user signs out, the auth service shall end the session. <!-- Source: "sign out" -->

FR-006: The auth service shall not store the password of a user in plain text. <!-- Source: "passwords" -->

## 4. Non-Functional Requirements

NFR-001: When a user requests a reset, the mailer shall send the email within 2 minutes of the request for 99% of requests. <!-- Source: "quickly" -->

## 5. Open Questions

Q-001: How many requests are allowed? <!-- Source: "limits" -->
"""

PLAN = """## 2. Phases

### Phase 1: Reset link

**Requirements:** FR-001, FR-002, NFR-001

**Verify:**

- FR-001: automated test asserting: When a user requests a reset, the mailer shall send one email with a link.
- FR-002: unit test that a link opened 15 minutes and 1 second after `sent_at` is rejected,
  and one opened at 15 minutes is accepted
- NFR-001: Test that when a user requests a reset, the mailer sends the email within 2 minutes of the request for 99% of requests.

**Open questions:** None.

### Phase 2: Sessions

**Requirements:** FR-005 to FR-006, FR-001

**Verify:**

- **FR-005:** sign in, sign out, then request a page with the old session cookie: the reply is HTTP 401

**Open questions:** None.

## 3. Blocked Requirements

**Requirements:** FR-003

Blocked by Q-001: rate limiting
"""


class Reading(unittest.TestCase):
    def test_written_requirements_without_withdrawn_lines_and_comments(self):
        requirements = copied.read_requirements(REQUIREMENTS)
        self.assertEqual(list(requirements), ["FR-001", "FR-002", "FR-005", "FR-006", "NFR-001"])
        self.assertEqual(requirements["FR-005"], "When a user signs out, the auth service shall end the session.")

    def test_ids_with_ranges(self):
        self.assertEqual(copied.ids_in("FR-001 to FR-003, NFR-002 and FR-010"),
                         ["FR-001", "FR-002", "FR-003", "NFR-002", "FR-010"])
        self.assertEqual(copied.ids_in("FR-007–FR-008"), ["FR-007", "FR-008"])
        # A range joins two IDs of one kind, low to high.
        self.assertEqual(copied.ids_in("FR-003 to NFR-005"), ["FR-003", "NFR-005"])

    def test_phases_and_verify_lines(self):
        plan = copied.read_plan(PLAN)
        # The Requirements line under section 3 is not a phase's.
        self.assertEqual(plan["phases"], [["FR-001", "FR-002", "NFR-001"], ["FR-005", "FR-006", "FR-001"]])
        self.assertEqual(plan["lines"], 4)
        self.assertEqual(sorted(plan["verify"]), ["FR-001", "FR-002", "FR-005", "NFR-001"])
        self.assertTrue(plan["verify"]["FR-002"].endswith("and one opened at 15 minutes is accepted"))
        self.assertTrue(plan["verify"]["FR-005"].startswith("sign in, sign out"))

    def test_one_line_for_several_ids(self):
        plan = copied.read_plan("### Phase 1: A\n\n**Verify:**\n\n- FR-001, FR-002: one test for both\n- FR-003 to FR-005: x\n")
        self.assertEqual(plan["lines"], 2)
        self.assertEqual(plan["verify"]["FR-002"], "one test for both")
        self.assertEqual(sorted(plan["verify"]), ["FR-001", "FR-002", "FR-003", "FR-004", "FR-005"])


class Kinds(unittest.TestCase):
    SENTENCE = 'When the holds service sets the status of a hold to "ready", the notification service shall send a pickup notice to the member.'

    def test_the_whole_sentence_is_a_copy_whatever_its_quotes_and_capitals(self):
        self.assertEqual(copied.kind(self.SENTENCE, "automated test asserting: " + self.SENTENCE), "copied")
        line = "Test: when the holds service sets the status of a hold to `ready`, the notification service shall send a pickup notice to the member"
        self.assertEqual(copied.kind(self.SENTENCE, line), "copied")

    def test_a_sentence_with_its_shall_changed_is_mostly_copied(self):
        line = "Test that when the holds service sets the status of a hold to ready, the notification service sends a pickup notice to the member."
        self.assertEqual(copied.kind(self.SENTENCE, line), "mostly")

    def test_a_line_that_names_an_input_and_a_result_is_a_check(self):
        line = "integration test: return a copy with one waiting hold at its pickup branch, then assert one pickup notice in the outbox for the hold's member"
        self.assertEqual(copied.kind(self.SENTENCE, line), "check")
        self.assertEqual(copied.kind(self.SENTENCE, "the notification service shall send a pickup notice"), "check")

    def test_each_requirement_is_counted_once(self):
        counted = copied.count(copied.read_requirements(REQUIREMENTS), copied.read_plan(PLAN))
        self.assertEqual(counted["kinds"], {"FR-001": "copied", "FR-002": "check", "FR-005": "check",
                                            "FR-006": "none", "NFR-001": "mostly"})
        # FR-001 is in two phases, so four of the five are in exactly one.
        self.assertEqual((counted["once"], counted["phases"], counted["lines"]), (4, 2, 4))

    def test_the_row(self):
        counted = copied.count(copied.read_requirements(REQUIREMENTS), copied.read_plan(PLAN))
        cells = [c.strip() for c in copied.row("x", counted, "").strip("|").split("|")]
        self.assertEqual(cells, ["x", "5", "4", "2", "4", "1", "1", "1", "2", "not known"])


class WrittenWith(unittest.TestCase):
    @staticmethod
    def call(name, **given):
        return json.dumps({"type": "assistant", "message": {"content": [{"type": "tool_use", "name": name, "input": given}]}})

    def test_a_write_call_to_the_plan(self):
        transcript = "\n".join([self.call("Read", file_path="/w/docs/a/requirements.md"),
                                self.call("Bash", command="ls"), self.call("Write", file_path="/w/docs/a/plan.md")])
        self.assertEqual(copied.written_with(transcript), "Write")

    def test_a_script_when_no_write_call_wrote_the_plan(self):
        transcript = "\n".join([self.call("Write", file_path="/w/gen_plan.py"), self.call("Bash", command="python3 gen_plan.py"), "not json"])
        self.assertEqual(copied.written_with(transcript), "script")

    def test_not_known_without_a_tool_call(self):
        self.assertEqual(copied.written_with(""), "")


class LargeInput(unittest.TestCase):
    def test_the_large_input_has_at_least_100_written_requirements(self):
        requirements = copied.input_requirements(BENCHMARK / "dev-library-lending")
        self.assertGreaterEqual(len(requirements), 100)
        reference = (BENCHMARK / "dev-library-lending" / "reference.md").read_text()
        stated = copied.re.search(r"^Written IDs \((\d+)\)", reference, copied.re.M)
        self.assertEqual(len(requirements), int(stated.group(1)))

    def test_the_references_flows_name_every_written_requirement_once(self):
        requirements = copied.input_requirements(BENCHMARK / "dev-library-lending")
        reference = (BENCHMARK / "dev-library-lending" / "reference.md").read_text()
        flows = copied.re.findall(r"^- F\d+, [^(]+\((\d+)\): (.+)$", reference, copied.re.M)
        named = [ident for size, ids in flows for ident in copied.ids_in(ids)]
        self.assertEqual([int(size) for size, _ in flows], [len(copied.ids_in(ids)) for _, ids in flows])
        self.assertEqual(sorted(named), sorted(requirements))


if __name__ == "__main__":
    unittest.main()
