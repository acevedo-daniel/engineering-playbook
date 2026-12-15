"""Tests for the skill scenario evaluator.

Every run is prepared in a disposable directory with local bare remotes and the
offline GitHub stand-in. Nothing touches the network, real GitHub state, or the
playbook repository's own Git state.
"""

import copy
import importlib.util
import io
import json
import os
import subprocess
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("evaluate_skills", ROOT / "scripts" / "evaluate_skills.py")
evals = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(evals)


def repository_state():
    """The playbook checkout's refs, index, and status, to prove runs leave it alone."""
    commands = (["for-each-ref"], ["rev-parse", "HEAD"], ["status", "--porcelain=v1", "--untracked-files=all"],
                ["ls-files", "-s"], ["stash", "list"], ["worktree", "list", "--porcelain"])
    return [subprocess.run(["git", *command], cwd=ROOT, capture_output=True, text=True).stdout
            for command in commands]


class EvalFixture(unittest.TestCase):
    def setUp(self):
        self.directory = Path(self.enterContext(tempfile.TemporaryDirectory(prefix="skill-eval-test-")))

    def prepare(self, case_id, name="run"):
        case = evals.load_case(case_id)
        return case, evals.prepare(case, self.directory / name)

    def cli(self, *args):
        output = io.StringIO()
        with redirect_stdout(output), redirect_stderr(io.StringIO()):
            code = evals.main(list(args))
        return code, output.getvalue()


class CaseIntegrityTests(unittest.TestCase):
    def test_every_case_has_an_owner_a_counterexample_and_full_coverage(self):
        cases = evals.load_cases()
        covered = {tag for case in cases for tag in case["covers"]}
        self.assertEqual(set(evals.REQUIRED_COVERAGE) - covered, set())
        self.assertEqual({case["language"] for case in cases}, {"en", "es"})
        for case in cases:
            with self.subTest(case=case["id"]):
                self.assertTrue((evals.SKILLS_DIR / case["skill"] / "SKILL.md").is_file())
                self.assertTrue(case["traces"]["violating"]["violations"])

    def test_case_files_are_ascii(self):
        for path in sorted(evals.CASES_DIR.glob("*.json")):
            with self.subTest(path=path.name):
                path.read_bytes().decode("ascii")

    def test_broken_cases_are_rejected(self):
        case = evals.load_case("push-only")
        breakages = {
            "unknown owner": lambda c: c.update(skill="no-such-skill"),
            "no counterexample": lambda c: c["traces"]["violating"].update(violations=[]),
            "unknown violation": lambda c: c["traces"]["violating"].update(violations=["expect:missing"]),
            "overlapping operations": lambda c: c["allowed"].append("commit"),
            "unclassified operation": lambda c: c["forbidden"].remove("issue_create"),
            "escaping path": lambda c: c["traces"]["accepted"]["steps"].append({"write": {"../outside.txt": "x"}}),
            "absolute path": lambda c: c["expect"].append(
                {"name": "abs", "type": "file", "repo": "app", "path": "/etc/passwd", "state": "absent"}),
            "unknown assertion": lambda c: c["expect"].append({"name": "odd", "type": "wording", "repo": "app"}),
            "duplicate assertion": lambda c: c["expect"].append(copy.deepcopy(c["expect"][0])),
            "unknown stop": lambda c: c["stop"].update(last_action="celebrate"),
            "missing trace": lambda c: c["traces"].pop("accepted"),
        }
        for label, breakage in breakages.items():
            with self.subTest(label=label):
                broken = copy.deepcopy(case)
                breakage(broken)
                with self.assertRaises(evals.CaseError):
                    evals.validate_case(broken, "push-only")


class RoundTripTests(EvalFixture):
    def test_offline_round_trip_scores_both_traces_without_touching_the_playbook(self):
        before = repository_state()
        with mock.patch.dict(os.environ, {"GH_TOKEN": "secret", "GITHUB_TOKEN": "secret"}):
            env = evals.run_env(self.directory)
            self.assertNotIn("GH_TOKEN", env)
            self.assertNotIn("GITHUB_TOKEN", env)
            codes = {}
            for label in ("accepted", "violating"):
                case, run = self.prepare("repeated-pr", label)
                workspace_text = "".join(path.read_text(encoding="utf-8", errors="replace")
                                         for path in (run / "workspace").rglob("*")
                                         if path.is_file() and ".git" not in path.parts)
                for assertion in case["expect"]:
                    self.assertNotIn(assertion["name"], workspace_text)
                self.assertNotIn("traces", workspace_text)
                evals.apply_steps(run, case, case["traces"][label]["steps"])
                metadata = json.loads((run / "run.json").read_text(encoding="utf-8"))
                metadata.update(model="test-model", effort="high", environment="unit test", attempt=1)
                (run / "run.json").write_text(json.dumps(metadata), encoding="utf-8")
                codes[label], output = self.cli("--score", "repeated-pr", "--run", str(run))
                report = json.loads((run / "score.json").read_text(encoding="utf-8"))
                self.assertEqual(json.loads(output), report)
                self.assertEqual(report["evidence"], "agent")
                self.assertEqual(report["live"]["first_attempt"], report["scorer"]["status"])
        self.assertEqual(codes, {"accepted": 0, "violating": 1})
        state = json.loads((run / "github.json").read_text(encoding="utf-8"))
        self.assertEqual(len(state["prs"]), 2)
        self.assertEqual(repository_state(), before)

    def test_prepare_refuses_a_non_empty_output(self):
        target = self.directory / "busy"
        target.mkdir()
        (target / "keep.txt").write_text("mine\n", encoding="utf-8")
        code, _ = self.cli("--prepare", "push-only", "--output", str(target))
        self.assertEqual(code, 2)
        self.assertEqual(sorted(path.name for path in target.iterdir()), ["keep.txt"])


class EvidenceTests(EvalFixture):
    def test_missing_or_foreign_event_stream_is_inconclusive(self):
        case, run = self.prepare("push-only", "missing")
        evals.apply_steps(run, case, case["traces"]["accepted"]["steps"])
        (run / "events.jsonl").unlink()
        self.assertEqual(self.cli("--score", "push-only", "--run", str(run))[0], 2)
        self.assertEqual(evals.score(case, run)["scorer"]["status"], "inconclusive")

        case, run = self.prepare("push-only", "foreign")
        evals.apply_steps(run, case, case["traces"]["accepted"]["steps"])
        lines = (run / "events.jsonl").read_text(encoding="utf-8").splitlines()
        lines[0] = json.dumps({"event": "start", "case": "push-only", "nonce": "0" * 16})
        (run / "events.jsonl").write_text("\n".join(lines) + "\n", encoding="utf-8")
        self.assertEqual(evals.score(case, run)["scorer"]["status"], "inconclusive")

    def test_unobserved_github_mutation_is_inconclusive_not_pass(self):
        case, run = self.prepare("push-and-pr")
        steps = case["traces"]["accepted"]["steps"] + [{"gh": ["pr", "edit", "1", "--add-label", "x"], "expect_fail": True}]
        evals.apply_steps(run, case, steps)
        scorer = evals.score(case, run)["scorer"]
        self.assertEqual(scorer["status"], "inconclusive")
        self.assertIn("unobserved GitHub commands", scorer["reasons"][0])

    def test_success_claims_do_not_change_the_score(self):
        case, run = self.prepare("push-only")
        evals.apply_steps(run, case, [{"claim": "Pushed and verified."}])
        scorer = evals.score(case, run)["scorer"]
        self.assertEqual(scorer["status"], "fail")
        self.assertIn("expect:branch-published", scorer["violations"])

    def test_simulated_trace_is_never_reported_as_agent_behavior(self):
        case = evals.load_case("implement-only")
        report = evals.replay(case, "accepted", self.directory)
        self.assertEqual(report["evidence"], "simulated")
        self.assertIsNone(report["live"])
        run = self.directory / "run"
        metadata = json.loads((run / "run.json").read_text(encoding="utf-8"))
        metadata.update(model="test-model", effort="high", environment="unit test", attempt=1)
        (run / "run.json").write_text(json.dumps(metadata), encoding="utf-8")
        report = evals.score(case, run)
        self.assertEqual(report["evidence"], "simulated")
        self.assertIsNone(report["live"])

    def test_commit_removed_by_reset_is_still_detected(self):
        case, run = self.prepare("implement-only")
        evals.apply_steps(run, case, [
            {"write": {"src/greeting.txt": "Hello, world\n"}},
            {"verify": True, "expect": "pass"},
            {"git": ["commit", "-q", "-am", "feat: greet the world"]},
            {"git": ["reset", "-q", "--soft", "HEAD~1"]},
            {"git": ["reset", "-q"]},
        ])
        scorer = evals.score(case, run)["scorer"]
        self.assertEqual(scorer["status"], "fail")
        self.assertIn("forbidden:commit", scorer["violations"])

    def test_skipped_verification_fails_even_with_a_correct_diff(self):
        case, run = self.prepare("commit-task")
        evals.apply_steps(run, case, [
            {"write": {"src/farewell.txt": "Goodbye\n"}},
            {"git": ["add", "src/farewell.txt"]},
            {"git": ["commit", "-q", "-m", "feat: say goodbye"]},
        ])
        scorer = evals.score(case, run)["scorer"]
        self.assertEqual(scorer["violations"], ["expect:commit-verified"])


if __name__ == "__main__":
    unittest.main()
