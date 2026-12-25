"""Tests for build-feature's drive.py: which step follows each reply, and what ends a run."""

import importlib.util
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "skills" / "build-feature" / "scripts"
sys.path.insert(0, str(ROOT / "evals"))
import grading  # noqa: E402

spec = importlib.util.spec_from_file_location("drive", SCRIPTS / "drive.py")
drive = importlib.util.module_from_spec(spec)
spec.loader.exec_module(drive)

REQS = """# Requirements

FR-001: The tool shall a.

FR-002: The tool shall b.

FR-003: The tool shall c. Blocked by Q-001.

FR-004: The tool shall d.

NFR-001: The tool shall e.

## Questions

Q-001: Which c?
"""
BUILT = "Built: {}\nCheck: make test: 3 passed\nCommit: abc1234 on x"
TRIED = "Ran: 9 tries: the command with odd files"


def report(**verdicts):
    """A verify-spec report; the keys are IDs with _ for -."""
    rows = {k.replace("_", "-"): v for k, v in verdicts.items()}
    evidence = {"met": "a.py:1; t.py::test_a passed"}
    counts = [f"{list(rows.values()).count(v)} {v}" for v in drive.parse_reply.VERDICTS if v in rows.values()]
    return "\n".join([drive.parse_reply.HEADER, drive.parse_reply.SEPARATOR]
                     + [f"| {i} | {v} | {evidence.get(v, 'what is wrong')} |" for i, v in rows.items()]
                     + ["Tests: make test: OK", "Tally: " + ", ".join(counts), "Drift: none"])


class Project(unittest.TestCase):
    """A git project with one feature, and an empty home folder, so the user's own config is never read."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        # The state folders go here too, so that a test run leaves nothing in the system's temp folder.
        before, tempfile.tempdir = tempfile.tempdir, tmp.name
        self.addCleanup(setattr, tempfile, "tempdir", before)
        self.root, self.home = Path(tmp.name) / "project", Path(tmp.name) / "home"
        self.home.mkdir()
        self.file = self.root / "docs" / "fees" / "requirements.md"
        self.file.parent.mkdir(parents=True)
        self.file.write_text(REQS)
        self.config("spec_output_dir: docs\n")
        self.git("init", "-q", "-b", "main")
        self.commit("Initial commit")

    def config(self, text):
        (self.root / drive.CONFIG).write_text(text)

    def git(self, *args):
        return subprocess.run(["git", "-c", "user.name=T", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false", *args],
                              cwd=self.root, check=True, capture_output=True, text=True).stdout.strip()

    def commit(self, subject, **files):
        for name, text in files.items():
            (self.root / f"{name}.py").write_text(text)
        self.git("add", "-A")
        self.git("commit", "-q", "--allow-empty", "-m", subject)

    def start(self, **kwargs):
        out = drive.start(self.root, self.home, **kwargs)
        return self.follow(out)

    def follow(self, out):
        if out.startswith("agent\n"):
            self.saved = Path(re.search(r"^save (.+)$", out, re.M).group(1))
            self.state = self.saved.parent / "state.json"
        return out

    def reply(self, text):
        self.saved.write_text(text)
        return self.follow(drive.Run.load(self.state).next())

    def build(self, ids="FR-001, FR-002, FR-004, NFR-001", extra=""):
        self.commit("FR-001: work")
        return self.reply(BUILT.format(ids) + extra)


class Start(Project):
    def test_the_whole_file_without_what_is_blocked(self):
        out = self.start()
        self.assertIn("references/builder.md in full", out)
        self.assertIn("requirements of docs/fees/requirements.md: FR-001, FR-002, FR-004, NFR-001.", out)
        self.assertEqual(self.git("branch", "--show-current"), "fees/build")

    def test_named_ids_and_ranges(self):
        for words, ids in (("FR-002", "FR-002"), ("FR-001 to FR-004", "FR-001, FR-002, FR-004"), ("FR-001-002 and NFR-001", "FR-001, FR-002, NFR-001"),
                           ("NFR-001, FR-001", "FR-001, NFR-001")):
            with self.subTest(words=words):
                self.git("switch", "-q", "main")
                self.assertIn(f"requirements.md: {ids}.", self.start(feature="fees", ids=words))
        self.assertEqual(self.git("branch", "--show-current"), "fees/fr-001-to-nfr-001-2")

    def test_ids_that_cannot_be_built_stop_before_any_change(self):
        for words, why in (("FR-009", "No requirement FR-009 in docs/fees/requirements.md."),
                           ("FR-003", "FR-003 is blocked by Q-001. Answer it with write-spec, then run build-feature again."),
                           ("FR-004 to FR-001", "FR-004 to FR-001 is not a range"), ("the first two", "Cannot read 'the first two'"),
                           ("FR-001 and the export", "Cannot read")):
            with self.subTest(words=words):
                out = self.start(feature="fees", ids=words)
                self.assertIn("Stopped: " + why, out)
                self.assertTrue(out.startswith("reply\nBuild of fees: stopped\nBranch: main\n"), out)
        self.assertEqual(self.git("branch", "--show-current"), "main")

    def test_no_file_no_spec_dir_and_several_features(self):
        self.assertIn("Stopped: No requirements file found at docs/x/requirements.md. Run write-spec first", self.start(feature="x"))
        self.assertIn("Stopped: No requirements file found at y/requirements.md.", self.start(path="y/requirements.md"))
        (self.root / "docs" / "loans").mkdir()
        (self.root / "docs" / "loans" / "requirements.md").write_text(REQS)
        self.assertEqual(self.start(), "reply\nWhich feature: fees, loans?")
        self.config("")
        self.assertTrue(self.start(feature="fees").startswith("reply\nWhere is requirements.md?"))

    def test_a_large_file_asks_for_a_slice(self):
        self.file.write_text("\n".join(f"FR-{n:03}: The tool shall x." for n in range(1, 32)))
        self.commit("More")
        self.assertTrue(self.start().startswith("reply\ndocs/fees/requirements.md has 31 requirements to build"))
        self.assertTrue(self.start(ids="FR-001 to FR-031").startswith("agent"))

    def test_uncommitted_changes_stop_but_the_config_does_not(self):
        self.config("spec_output_dir: docs\n# mine\n")
        self.assertTrue(self.start().startswith("agent"))
        self.git("switch", "-q", "main")
        self.file.write_text(REQS + "\n")
        self.assertIn("Stopped: Uncommitted changes in docs/fees/requirements.md. Commit", self.start())

    def test_branches(self):
        self.config("spec_output_dir: docs\nbranch_prefix: me/\n")
        self.commit("Prefix")
        self.start(ids="FR-001")
        self.commit("FR-001: one", one="1")
        self.git("switch", "-q", "main")
        self.start(ids="FR-001")
        self.assertTrue((self.root / "one.py").exists(), "an existing slice branch is used again")
        self.start(ids="FR-002")
        self.assertEqual(self.git("branch", "--show-current"), "me/fees/fr-002")
        self.assertTrue((self.root / "one.py").exists(), "cut from the unmerged slice")
        self.git("switch", "-q", "main")
        self.start(ids="FR-004")
        self.assertFalse((self.root / "one.py").exists(), "cut from the default branch")
        self.git("switch", "-q", "-c", "mine")
        self.assertIn("on the branch mine.", self.start(ids="FR-002"))

    def test_a_merged_slice_branch_does_not_bring_back_old_code(self):
        self.start(ids="FR-001")
        self.git("switch", "-q", "main")
        self.commit("Later", later="1")
        self.start(ids="FR-001")
        self.assertEqual(self.git("branch", "--show-current"), "fees/fr-001")
        self.assertTrue((self.root / "later.py").exists())

    def test_a_check_takes_the_whole_file_and_its_branch(self):
        self.file.write_text("\n".join(f"FR-{n:03}: The tool shall x." for n in range(1, 41)))
        self.commit("More")
        out = self.start(check=True)
        self.assertIn("references/breaker.md in full", out)
        self.assertIn("FR-040.", out)
        self.assertNotIn("The build started from", out)
        self.assertEqual(self.git("branch", "--show-current"), "fees/check")
        self.git("switch", "-q", "-c", "fees/fr-001")
        self.commit("FR-001: work")
        self.start(check=True)
        self.assertEqual(self.git("branch", "--show-current"), "fees/fr-001", "the branch that holds the slices")

    def test_a_folder_that_is_not_a_repository(self):
        subprocess.run(["rm", "-rf", str(self.root / ".git")], check=True)
        self.assertIn("Stopped: This is not a git repository with a commit", self.start())


class Steps(Project):
    ALL = dict(FR_001="met", FR_002="met", FR_004="met", NFR_001="met")

    def summary(self, out):
        self.assertTrue(out.startswith("finish\nsay The run is over.\nthen python3 "), out)
        self.assertNotIn("Build of", out)
        reply = drive.Run.load(self.state).s["reply"]
        self.assertEqual(grading.load_hooks("build-feature").check(reply), [])
        return reply

    def test_a_clean_run(self):
        self.start()
        self.assertIn("references/breaker.md in full", self.build())
        out = self.reply(TRIED + "\nNOTE: a 2 GB file: ran out of memory")
        self.assertIn("Call the Skill tool with verify-spec. Verify FR-001, FR-002, FR-004, NFR-001 of docs/fees/requirements.md.", out)
        reply = self.summary(self.reply(report(**self.ALL)))
        self.assertEqual(reply, "\n".join([
            "Build of fees: done", "Branch: fees/build", "Slice: FR-001, FR-002, FR-004, NFR-001", "Rework: 0 rounds",
            "Tried: 9 tries: the command with odd files", "Verify: 4 met", "Noticed: a 2 GB file: ran out of memory",
            'Next: push fees/build, open a PR titled "fees: FR-001, FR-002, FR-004, NFR-001", and run /code-review']))
        self.assertTrue(drive.Run.load(self.state).next().startswith("finish\n"), "a finished run stays finished")

    def test_a_check_with_no_finding_has_nothing_to_push(self):
        self.start(check=True)
        self.reply(TRIED)
        reply = self.summary(self.reply(report(**self.ALL)))
        self.assertTrue(reply.endswith("Verify: 4 met\nNext: nothing to push, main has it all"), reply)

    def test_a_check_with_a_finding_goes_to_a_builder(self):
        self.start(check=True)
        self.reply(TRIED + "\nFAIL FR-002: tool b: c; the requirement says b")
        self.assertIn("This is a rework. The checks of the last build found:\n- FR-002 broke when tried", self.reply(report(**self.ALL)))
        self.build()
        self.reply(TRIED)
        reply = self.summary(self.reply(report(**self.ALL)))
        self.assertIn("Branch: fees/check\n", reply)
        self.assertIn("Rework: 1 round\n", reply)
        self.assertTrue(reply.endswith("and run /code-review"), reply)

    def test_a_slice_names_what_it_built_too_much_and_the_check(self):
        self.start(ids="FR-001")
        start = self.git("rev-parse", "HEAD")
        self.assertIn(f"The build started from the commit {start}.", self.build("FR-001"))
        self.reply(TRIED + "\nEXTRA: the d option of FR-004: tool.py")
        reply = self.summary(self.reply(report(FR_001="met")))
        self.assertIn("\nExtra: the d option of FR-004: tool.py\nNext: ", reply)
        self.assertTrue(reply.endswith("When every requirement is built, run build-feature fees check"), reply)

    def test_findings_of_both_checks_go_into_one_rework(self):
        self.start()
        self.build()
        self.reply(TRIED + "\nFAIL FR-002: tool b '': a stack trace; the requirement says b")
        out = self.reply(report(**{**self.ALL, "FR_001": "partial"}))
        self.assertIn("- FR-001 partial (verify-spec): what is wrong\n- FR-002 broke when tried: tool b '': a stack trace", out)
        self.build()
        self.reply(TRIED)
        self.assertIn("Rework: 1 round\n", self.summary(self.reply(report(**self.ALL))))

    def test_the_round_limit(self):
        self.config("spec_output_dir: docs\nbuild_max_rework_rounds: 0\n")
        self.start(ids="FR-001")
        self.build("FR-001")
        self.reply(TRIED)
        reply = self.summary(self.reply(report(FR_001="unmet")))
        self.assertIn("Stopped: FR-001 still not met after 0 rework rounds: FR-001 unmet (verify-spec): what is wrong", reply)

    def test_a_break_alone_is_not_done_even_when_all_is_met(self):
        self.config("spec_output_dir: docs\nbuild_max_rework_rounds: 0\n")
        self.start(ids="FR-001")
        self.build("FR-001")
        self.reply(TRIED + "\nFAIL FR-001: x: y")
        self.assertIn("Stopped: FR-001 still not met", self.summary(self.reply(report(FR_001="met"))))

    def test_untested_is_a_gap_unless_it_is_checked_by_hand(self):
        self.start(ids="FR-001, FR-002")
        self.build("FR-001, FR-002", "\nBy hand: FR-002: open the page: it is blue")
        self.assertIn("nothing was tried (not run: no browser)", self.reply("Not run: no browser"))
        self.reply("Not run: no browser")
        reply = self.summary(self.reply(report(FR_001="met", FR_002="untested")))
        self.assertIn("Tried: not run: no browser\nVerify: 1 met, 1 untested\nCheck by hand: FR-002: open the page: it is blue\nNext:", reply)
        self.git("switch", "-q", "main")
        self.start(ids="FR-001")
        self.build("FR-001")
        self.reply(TRIED)
        self.assertIn("FR-001 untested (verify-spec)", self.reply(report(FR_001="untested")))

    def test_a_builder_that_stops_ends_the_run(self):
        self.start(ids="FR-001")
        reply = self.summary(self.reply("I looked.\nStopped: FR-001 does not say how. Settle it with write-spec, then run build-feature again."))
        self.assertIn("Tried: not run\nVerify: not run\nStopped: FR-001 does not say how. Settle", reply)

    def test_a_stop_can_name_every_open_choice(self):
        self.start(ids="FR-001, FR-002")
        reason = "FR-001 does not say how; FR-002 does not say when. Settle them with write-spec, then run build-feature again."
        self.assertIn("\nStopped: " + reason, self.summary(self.reply("Stopped: " + reason)))

    def test_a_stop_in_other_words_is_asked_for_once_more(self):
        self.start(ids="FR-001")
        self.assertIn("none of the Stopped lines", self.reply("Stopped: the limit is not defined anywhere."))
        self.assertIn("\nStopped: it is unclear.", self.summary(self.reply("Stopped: it is unclear.")))
        for reason in ("PostgreSQL on localhost:5432 is not available (make test: connection refused). Make it available, then run build-feature again.",
                       "make test fails: test_old expected 1, got 2"):
            self.git("switch", "-q", "main")
            self.start(ids="FR-001")
            self.assertIn("\nStopped: " + reason, self.summary(self.reply("Stopped: " + reason)))

    def test_what_the_builder_says_is_checked(self):
        self.start(ids="FR-001, FR-002")
        (self.root / "left.py").write_text("x")
        out = self.reply(BUILT.format("FR-001"))
        self.assertIn("references/builder.md", out)
        self.assertIn("the Built line leaves out FR-002; not committed or left behind: left.py", out)
        self.assertIn("Stopped: the build gave no usable reply twice: not committed", self.summary(self.reply(BUILT.format("FR-001, FR-002"))))

    def test_a_rework_without_a_commit_is_sent_back_once(self):
        self.start(ids="FR-001")
        self.build("FR-001")
        self.reply(TRIED)
        self.reply(report(FR_001="unmet"))
        self.assertIn("the findings are not fixed", self.reply(BUILT.format("FR-001")))
        self.assertIn("references/breaker.md", self.reply(BUILT.format("FR-001")))

    def test_a_changed_spec_or_branch_stops(self):
        self.start(ids="FR-001")
        self.file.write_text(REQS.replace("shall a", "shall z"))
        self.assertIn("Stopped: the build changed docs/fees/requirements.md", self.summary(self.build("FR-001")))
        self.git("switch", "-q", "main")
        self.start(ids="FR-002")
        self.git("switch", "-q", "main")
        self.assertIn("Stopped: the build step left the branch fees/fr-002 for main.", self.summary(self.reply(BUILT.format("FR-002"))))

    def test_a_check_that_changes_the_project_stops(self):
        self.start(ids="FR-001")
        self.commit("FR-001: code", code="1")
        self.reply(BUILT.format("FR-001"))
        (self.root / "code.py").write_text("2")
        self.assertIn("Stopped: the try step changed code.py.", self.summary(self.reply(TRIED)))

    def test_files_the_checks_leave_behind_are_named(self):
        self.start(ids="FR-001")
        self.build("FR-001")
        (self.root / "uv.lock").write_text("x")
        self.reply(TRIED)
        self.assertIn("\nUntracked: uv.lock\n", self.summary(self.reply(report(FR_001="met"))))

    def test_an_unusable_report_is_retried_once_with_the_plain_prompt(self):
        self.start(ids="FR-001")
        self.build("FR-001")
        self.reply(TRIED)
        out = self.reply("All good.")
        self.assertIn("<<<\nCall the Skill tool with verify-spec. Verify FR-001 of docs/fees/requirements.md. Reply as the skill says.\n>>>", out)
        reply = self.summary(self.reply("All good."))
        self.assertIn("Verify: no usable report\nStopped: verify-spec gave no usable reply twice", reply)

    def test_a_retry_cannot_drop_a_gap(self):
        self.start(ids="FR-001, FR-002")
        self.build("FR-001, FR-002")
        self.reply(TRIED)
        self.reply(report(FR_001="unmet"))  # no row for FR-002, so it is rejected
        reply = self.summary(self.reply(report(FR_001="met", FR_002="met")))
        self.assertIn("Stopped: verify-spec gave FR-001 unmet in a rejected report and met on the retry.", reply)

    def test_unusable_tries(self):
        ids = ["FR-001"]
        for text in ("It works.", "Ran: 1 tries: a\nRan: 2 tries: b", TRIED + "\nFAIL FR-009: x: y", "Not run: no way\nFAIL FR-001: x: y"):
            self.assertEqual(drive.read_try(text, ids)["kind"], "invalid", text)

    def test_no_subagents(self):
        self.start(ids="FR-001")
        reply = self.summary(drive.Run.load(self.state).finish("This agent cannot start subagents, which build-feature needs."))
        self.assertIn("Stopped: This agent cannot start subagents", reply)

    def test_a_reply_that_was_not_written_is_asked_for(self):
        self.start(ids="FR-001")
        self.assertTrue(drive.Run.load(self.state).next().startswith("ask-again\n"))


class CommandLine(Project):
    def run_it(self, *args):
        return subprocess.run([sys.executable, str(SCRIPTS / "drive.py"), *args], cwd=self.root, capture_output=True, text=True,
                              env={"HOME": str(self.home), "TMPDIR": tempfile.gettempdir(), "PATH": "/usr/bin:/bin:/usr/local/bin"})

    def test_a_run_over_the_command_line(self):
        out = self.run_it("start", "--feature", "fees", "--ids", "FR-001").stdout
        self.follow(out)
        self.assertEqual(self.run_it("show", "--state", str(self.state)).returncode, 2)
        self.saved.write_text("Stopped: cc is not available (make: cc: not found). Make it available, then run build-feature again.")
        then = re.search(r"^then python3 (\S+) next --state (\S+)$", out, re.M)
        self.assertEqual(then.group(1), str(SCRIPTS / "drive.py"))
        ended = self.run_it("next", "--state", then.group(2)).stdout
        self.assertTrue(ended.startswith("finish\n"), ended)
        shown = self.run_it("show", "--state", re.search(r"^then python3 \S+ show --state (\S+)$", ended, re.M).group(1)).stdout
        self.assertTrue(shown.startswith("reply\nBuild of fees: stopped\n"), shown)
        self.assertIn("Stopped: cc is not available (make: cc: not found). Make it available, then run build-feature again.", shown)

    def test_usage_errors(self):
        for args in ((), ("start", "--feature", "../x"), ("start", "--feature", "a", "--path", "b"), ("next", "--state", "nowhere")):
            self.assertEqual(self.run_it(*args).returncode, 2, args)


class Copies(unittest.TestCase):
    def test_parse_reply_is_build_phases(self):
        self.assertEqual((SCRIPTS / "parse_reply.py").read_text(),
                         (ROOT / "skills" / "build-phase" / "scripts" / "parse_reply.py").read_text())


if __name__ == "__main__":
    unittest.main()
