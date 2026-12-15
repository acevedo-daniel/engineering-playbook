"""Tests for the git-delivery branch cleanup checker.

Every case runs in disposable Git repositories with a bare local remote and a fake
GitHub CLI. Nothing touches the network, real GitHub state, or the user's branches.
"""

import hashlib
import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHECKER = ROOT / ".agents" / "skills" / "git-delivery" / "scripts" / "check_branch_cleanup.py"
BRANCH = "feature/done"

FAKE_GH = r'''
import json, os, re, sys
args = sys.argv[1:]
with open(os.environ["FAKE_GH_LOG"], "a", encoding="utf-8") as log:
    log.write(json.dumps(args) + "\n")
with open(os.environ["FAKE_GH_STATE"], encoding="utf-8") as handle:
    state = json.load(handle)

def reply(value):
    print(json.dumps(value))
    sys.exit(0)

def fail(message):
    sys.stderr.write(message + "\n")
    sys.exit(1)

if args[:2] == ["repo", "view"]:
    reply(state["repo"])
if args[:2] == ["pr", "view"]:
    pr = state["prs"].get(args[2])
    if pr is None:
        fail("no pull requests found")
    reply(pr)
if args[:2] == ["pr", "list"]:
    reply(state["open"].get(args[args.index("--head") + 1], []))
if args[:1] == ["api"] and len(args) == 2:
    match = re.fullmatch(r"repos/[^/]+/[^/]+/branches/(.+)", args[1])
    branch = state["branches"].get(match.group(1)) if match else None
    if branch is None:
        fail("Not Found (HTTP 404)")
    reply(branch)
fail("unsupported fake gh call: " + " ".join(args))
'''

READ_ONLY_GH = (["repo", "view"], ["pr", "view"], ["pr", "list"], ["api"])


class Fixture:
    def __init__(self, directory):
        self.directory = Path(directory)
        self.origin = self.directory / "origin.git"
        self.work = self.directory / "work"
        self.peer = self.directory / "peer"
        self.bin = self.directory / "bin"
        self.state_path = self.directory / "gh-state.json"
        self.log_path = self.directory / "gh-log.jsonl"
        global_config = self.directory / "gitconfig"
        global_config.write_text("", encoding="utf-8")
        self.env = {key: value for key, value in os.environ.items() if not key.startswith(("GIT_", "GH_"))}
        self.env.update(
            GIT_CONFIG_GLOBAL=str(global_config),
            GIT_CONFIG_NOSYSTEM="1",
            GIT_AUTHOR_NAME="Fixture",
            GIT_AUTHOR_EMAIL="fixture@example.invalid",
            GIT_COMMITTER_NAME="Fixture",
            GIT_COMMITTER_EMAIL="fixture@example.invalid",
            FAKE_GH_STATE=str(self.state_path),
            FAKE_GH_LOG=str(self.log_path),
        )
        self.install_fake_gh()
        self.env["PATH"] = str(self.bin) + os.pathsep + self.env.get("PATH", "")

    def install_fake_gh(self):
        self.bin.mkdir()
        script = self.bin / "fake_gh.py"
        script.write_text(FAKE_GH, encoding="utf-8")
        if os.name == "nt":
            (self.bin / "gh.cmd").write_text(f'@"{sys.executable}" "{script}" %*\r\n', encoding="ascii")
        else:
            launcher = self.bin / "gh"
            launcher.write_text(f'#!/bin/sh\nexec "{sys.executable}" "{script}" "$@"\n', encoding="ascii")
            launcher.chmod(launcher.stat().st_mode | stat.S_IEXEC)

    def git(self, *args, cwd=None, check=True):
        completed = subprocess.run(["git", *args], cwd=cwd or self.work, env=self.env,
                                   capture_output=True, text=True)
        if check and completed.returncode != 0:
            raise AssertionError(f"git {' '.join(args)} failed: {completed.stderr}")
        return completed

    def sha(self, ref, cwd=None):
        return self.git("rev-parse", ref, cwd=cwd).stdout.strip()

    def commit(self, name, content, cwd=None, message=None):
        cwd = cwd or self.work
        (Path(cwd) / name).write_text(content, encoding="utf-8")
        self.git("add", name, cwd=cwd)
        self.git("commit", "-q", "-m", message or f"Add {name}", cwd=cwd)

    def build(self, merge="squash"):
        self.git("init", "-q", "--bare", "-b", "main", str(self.origin), cwd=self.directory)
        self.git("init", "-q", "-b", "main", str(self.work), cwd=self.directory)
        self.commit("README.md", "base\n")
        self.git("remote", "add", "origin", str(self.origin))
        self.git("push", "-q", "-u", "origin", "main")
        self.git("branch", "other")
        self.git("switch", "-q", "-c", BRANCH)
        self.commit("feature.txt", "one\n")
        self.commit("feature.txt", "two\n", message="Refine feature")
        self.git("push", "-q", "-u", "origin", BRANCH)
        self.head = self.sha("HEAD")
        self.git("switch", "-q", "main")
        if merge == "regular":
            self.git("merge", "-q", "--no-ff", "-m", "Merge feature", BRANCH)
        else:
            self.git("merge", "-q", "--squash", BRANCH)
            self.git("commit", "-q", "-m", "feat: add feature (#7)")
        self.git("push", "-q", "origin", "main")
        self.merge = self.sha("HEAD")
        self.git("fetch", "-q", "--prune", "origin")
        self.git("clone", "-q", str(self.origin), str(self.peer), cwd=self.directory)
        self.state = {
            "repo": {"nameWithOwner": "acme/app", "defaultBranchRef": {"name": "main"}},
            "prs": {"7": {
                "number": 7,
                "state": "MERGED",
                "url": "https://github.com/acme/app/pull/7",
                "headRefName": BRANCH,
                "headRefOid": self.head,
                "baseRefName": "main",
                "mergeCommit": {"oid": self.merge},
                "isCrossRepository": False,
            }},
            "open": {},
            "branches": {BRANCH: {"name": BRANCH, "protected": False}, "main": {"name": "main", "protected": True}},
        }
        return self

    def pr(self, **changes):
        self.state["prs"]["7"].update(changes)

    def snapshot(self):
        quiet = dict(self.env, GIT_OPTIONAL_LOCKS="0")

        def read(*args):
            return subprocess.run(["git", *args], cwd=self.work, env=quiet, capture_output=True,
                                  text=True, check=True).stdout

        git_dir = Path(read("rev-parse", "--absolute-git-dir").strip())
        index = git_dir / "index"
        return {
            "refs": read("for-each-ref", "--format=%(refname) %(objectname)"),
            "head": (git_dir / "HEAD").read_text(encoding="utf-8"),
            "worktrees": read("worktree", "list", "--porcelain"),
            "status": read("status", "--porcelain=v2", "--branch", "--untracked-files=all"),
            "config": read("config", "--local", "--list"),
            "index": hashlib.sha256(index.read_bytes()).hexdigest() if index.exists() else None,
            "origin": subprocess.run(["git", "for-each-ref", "--format=%(refname) %(objectname)"],
                                     cwd=self.origin, env=quiet, capture_output=True, text=True,
                                     check=True).stdout,
        }

    def check(self, branch=BRANCH, base="main", pr=7, path=None):
        self.state_path.write_text(json.dumps(self.state), encoding="utf-8")
        env = dict(self.env)
        if path is not None:
            env["PATH"] = path
        before = self.snapshot()
        completed = subprocess.run(
            [sys.executable, str(CHECKER), "--repo", str(self.work), "--remote", "origin",
             "--base", base, "--branch", branch, "--pr", str(pr)],
            cwd=CHECKER.parent, env=env, capture_output=True, text=True)
        after = self.snapshot()
        if before != after:
            raise AssertionError(f"checker changed repository state: {before} != {after}")
        if self.log_path.exists():
            for line in self.log_path.read_text(encoding="utf-8").splitlines():
                call = json.loads(line)
                if not any(call[:len(prefix)] == prefix for prefix in READ_ONLY_GH) or "-X" in call:
                    raise AssertionError(f"checker made a non-read gh call: {call}")
        try:
            result = json.loads(completed.stdout)
        except ValueError:
            raise AssertionError(f"checker printed invalid JSON: {completed.stdout!r} {completed.stderr!r}")
        return completed.returncode, result


class BranchCleanupTest(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.mkdtemp(prefix="branch-cleanup-")
        self.addCleanup(remove_tree, self.temporary)

    def fixture(self, merge="squash"):
        return Fixture(self.temporary).build(merge)

    def assertDecision(self, outcome, code, decision, reason=None):
        exit_code, result = outcome
        self.assertEqual((exit_code, result["decision"]), (code, decision), result)
        if reason is not None:
            self.assertIn(reason, result["reason"])
        return result

    def test_regular_merge_allows_safe_local_deletion(self):
        fixture = self.fixture("regular")
        result = self.assertDecision(fixture.check(), 0, "eligible")
        self.assertEqual(result["refs"]["local"]["delete"], "safe")
        self.assertEqual(result["refs"]["remote"]["delete"], "guarded")
        self.assertEqual(result["expected_head"], fixture.head)
        self.assertEqual(result["merge_sha"], fixture.merge)
        self.assertEqual(result["base_state"], "current")

    def test_squash_merge_needs_guarded_local_deletion(self):
        fixture = self.fixture()
        result = self.assertDecision(fixture.check(), 0, "eligible")
        self.assertEqual(result["refs"]["local"]["delete"], "guarded")
        self.assertFalse(result["switch_to_base_first"])

    def test_remote_already_deleted(self):
        fixture = self.fixture()
        fixture.git("push", "-q", "origin", "--delete", BRANCH)
        fixture.git("fetch", "-q", "--prune", "origin")
        result = self.assertDecision(fixture.check(), 0, "eligible")
        self.assertIsNone(result["refs"]["remote"]["sha"])
        self.assertTrue(result["refs"]["local"]["eligible"])

    def test_both_refs_absent_is_already_clean(self):
        fixture = self.fixture()
        fixture.git("push", "-q", "origin", "--delete", BRANCH)
        fixture.git("fetch", "-q", "--prune", "origin")
        fixture.git("branch", "-q", "-D", BRANCH)
        self.assertDecision(fixture.check(), 0, "clean")

    def test_repeated_run_gives_the_same_answer(self):
        fixture = self.fixture()
        self.assertEqual(fixture.check(), fixture.check())

    def test_open_pr_is_pending(self):
        fixture = self.fixture()
        fixture.pr(state="OPEN", mergeCommit=None)
        self.assertDecision(fixture.check(), 1, "preserve", "open")

    def test_closed_unmerged_pr_is_preserved(self):
        fixture = self.fixture()
        fixture.pr(state="CLOSED", mergeCommit=None)
        self.assertDecision(fixture.check(), 1, "preserve", "closed")

    def test_missing_merge_commit_is_unavailable(self):
        fixture = self.fixture()
        fixture.pr(mergeCommit={"oid": "f" * 40})
        self.assertDecision(fixture.check(), 2, "unavailable", "not available")
        fixture.pr(mergeCommit=None)
        self.assertDecision(fixture.check(), 2, "unavailable", "no merge commit")

    def test_merge_commit_outside_refreshed_base_is_unavailable(self):
        fixture = self.fixture()
        fixture.pr(mergeCommit={"oid": fixture.head})
        self.assertDecision(fixture.check(), 2, "unavailable", "not in origin/main")

    def test_changed_local_tip_is_preserved(self):
        fixture = self.fixture()
        fixture.git("switch", "-q", BRANCH)
        fixture.commit("later.txt", "new work\n")
        fixture.git("switch", "-q", "main")
        result = self.assertDecision(fixture.check(), 1, "preserve", "local tip differs")
        self.assertFalse(result["refs"]["local"]["eligible"])

    def test_changed_remote_tip_is_preserved(self):
        fixture = self.fixture()
        fixture.git("switch", "-q", BRANCH, cwd=fixture.peer)
        fixture.commit("reuse.txt", "reused branch\n", cwd=fixture.peer)
        fixture.git("push", "-q", "origin", BRANCH, cwd=fixture.peer)
        fixture.git("fetch", "-q", "--prune", "origin")
        self.assertDecision(fixture.check(), 1, "preserve", "remote tip differs")

    def test_branch_in_other_worktree_is_preserved(self):
        fixture = self.fixture()
        fixture.git("worktree", "add", "-q", str(fixture.directory / "linked"), BRANCH)
        self.assertDecision(fixture.check(), 1, "preserve", "another worktree")

    def test_clean_checkout_of_branch_switches_to_base_first(self):
        fixture = self.fixture()
        fixture.git("switch", "-q", BRANCH)
        result = self.assertDecision(fixture.check(), 0, "eligible")
        self.assertTrue(result["switch_to_base_first"])

    def test_dirty_checkout_is_preserved(self):
        fixture = self.fixture()
        fixture.git("switch", "-q", BRANCH)
        (fixture.work / "notes.txt").write_text("unsaved\n", encoding="utf-8")
        self.assertDecision(fixture.check(), 1, "preserve", "uncommitted changes")

    def test_divergent_base_is_preserved(self):
        fixture = self.fixture()
        fixture.commit("local.txt", "local only\n")
        result = self.assertDecision(fixture.check(), 1, "preserve", "diverged")
        self.assertEqual(result["base_state"], "diverged")

    def test_stale_local_base_can_fast_forward(self):
        fixture = self.fixture()
        fixture.git("reset", "-q", "--hard", "HEAD~1")
        result = self.assertDecision(fixture.check(), 0, "eligible")
        self.assertEqual(result["base_state"], "fast-forward")

    def test_protected_branch_is_preserved(self):
        fixture = self.fixture()
        fixture.state["branches"][BRANCH]["protected"] = True
        self.assertDecision(fixture.check(), 1, "preserve", "protected")
        del fixture.state["branches"][BRANCH]
        self.assertDecision(fixture.check(), 2, "unavailable", "Not Found")

    def test_default_branch_is_preserved(self):
        fixture = self.fixture()
        fixture.state["repo"]["defaultBranchRef"]["name"] = BRANCH
        self.assertDecision(fixture.check(), 1, "preserve", "default branch")

    def test_wrong_base_is_unavailable(self):
        fixture = self.fixture()
        self.assertDecision(fixture.check(base="develop"), 2, "unavailable", "PR base")

    def test_wrong_head_branch_is_unavailable(self):
        fixture = self.fixture()
        self.assertDecision(fixture.check(branch="other"), 2, "unavailable", "head branch")

    def test_wrong_repository_is_unavailable(self):
        fixture = self.fixture()
        fixture.pr(url="https://github.com/acme/other/pull/7")
        self.assertDecision(fixture.check(), 2, "unavailable", "belongs to acme/other")
        fixture.pr(url="https://github.com/acme/app/pull/7")
        fixture.git("remote", "set-url", "origin", "https://github.com/someone/app.git")
        self.assertDecision(fixture.check(), 2, "unavailable", "is not acme/app")

    def test_fork_pr_is_unavailable(self):
        fixture = self.fixture()
        fixture.pr(isCrossRepository=True)
        self.assertDecision(fixture.check(), 2, "unavailable", "fork")

    def test_other_upstream_is_unavailable(self):
        fixture = self.fixture()
        fixture.git("config", f"branch.{BRANCH}.merge", "refs/heads/elsewhere")
        self.assertDecision(fixture.check(), 2, "unavailable", "different remote branch")

    def test_active_pr_for_branch_is_preserved(self):
        fixture = self.fixture()
        fixture.state["open"][BRANCH] = [{"number": 9}]
        self.assertDecision(fixture.check(), 1, "preserve", "#9")

    def test_unknown_pr_is_unavailable(self):
        fixture = self.fixture()
        self.assertDecision(fixture.check(pr=8), 2, "unavailable", "gh pr failed")

    def test_missing_github_cli_is_unavailable(self):
        fixture = self.fixture()
        git_only = fixture.directory / "git-only"
        git_only.mkdir()
        git = shutil.which("git")
        if os.name == "nt":
            path = str(Path(git).parent)
        else:
            os.symlink(git, git_only / "git")
            path = str(git_only)
        self.assertIsNone(shutil.which("gh", path=path))
        self.assertDecision(fixture.check(path=path), 2, "unavailable", "gh is not available")

    def test_documented_closure_sequence(self):
        fixture = self.fixture()
        fixture.git("switch", "-q", BRANCH)
        fixture.git("fetch", "-q", "--prune", "origin")
        result = self.assertDecision(fixture.check(), 0, "eligible")
        self.assertTrue(result["switch_to_base_first"])
        fixture.git("switch", "-q", "main")
        fixture.git("merge", "-q", "--ff-only", "origin/main")
        result = self.assertDecision(fixture.check(), 0, "eligible")
        expected = result["expected_head"]
        self.assertEqual(result["refs"]["local"]["delete"], "guarded")
        fixture.git("update-ref", "-d", f"refs/heads/{BRANCH}", expected)
        fixture.git("push", "-q", f"--force-with-lease=refs/heads/{BRANCH}:{expected}",
                    "origin", f":refs/heads/{BRANCH}")
        fixture.git("fetch", "-q", "--prune", "origin")
        self.assertDecision(fixture.check(), 0, "clean")
        self.assertEqual(fixture.git("branch", "--show-current").stdout.strip(), "main")
        self.assertEqual(fixture.sha("main"), fixture.sha("origin/main"))
        self.assertTrue(fixture.git("rev-parse", "--verify", "--quiet", "refs/heads/other", check=False).stdout)
        self.assertEqual(fixture.git("status", "--porcelain").stdout, "")

    def test_deletion_refuses_tips_that_moved_after_the_check(self):
        fixture = self.fixture()
        expected = self.assertDecision(fixture.check(), 0, "eligible")["expected_head"]
        fixture.git("switch", "-q", BRANCH)
        fixture.commit("late.txt", "late work\n")
        fixture.git("switch", "-q", "main")
        moved_local = fixture.sha(BRANCH)
        refused = fixture.git("update-ref", "-d", f"refs/heads/{BRANCH}", expected, check=False)
        self.assertNotEqual(refused.returncode, 0)
        self.assertEqual(fixture.sha(BRANCH), moved_local)
        fixture.git("switch", "-q", BRANCH, cwd=fixture.peer)
        fixture.commit("late.txt", "late remote work\n", cwd=fixture.peer)
        fixture.git("push", "-q", "origin", BRANCH, cwd=fixture.peer)
        moved_remote = fixture.sha(BRANCH, cwd=fixture.peer)
        refused = fixture.git("push", "-q", f"--force-with-lease=refs/heads/{BRANCH}:{expected}",
                              "origin", f":refs/heads/{BRANCH}", check=False)
        self.assertNotEqual(refused.returncode, 0)
        remote_tip = fixture.git("rev-parse", f"refs/heads/{BRANCH}", cwd=fixture.origin).stdout.strip()
        self.assertEqual(remote_tip, moved_remote)


def remove_tree(path):
    def retry_writable(function, target, _error):
        os.chmod(target, stat.S_IWRITE)
        function(target)

    if sys.version_info >= (3, 12):
        shutil.rmtree(path, onexc=retry_writable)
    else:
        shutil.rmtree(path, onerror=retry_writable)


if __name__ == "__main__":
    unittest.main()
