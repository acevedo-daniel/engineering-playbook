"""Tests for the apply-playbook local-docs check: what may be deleted and what must survive.

Every case runs in a disposable Git repository with a fake GitHub CLI that logs its
calls. Nothing queries real GitHub state.
"""

import contextlib
import hashlib
import importlib.util
import io
import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
CHECK = ROOT / ".agents" / "skills" / "apply-playbook" / "scripts" / "check_local_docs.py"
REPO = "acme/app"
SHA_A = "a" * 40
SHA_B = "b" * 40

FAKE_GH = r'''
import json, os, sys
args = sys.argv[1:]
with open(os.environ["FAKE_GH_LOG"], "a", encoding="utf-8") as log:
    log.write(json.dumps(args) + "\n")
with open(os.environ["FAKE_GH_STATE"], encoding="utf-8") as handle:
    state = json.load(handle)
if state.get("fail"):
    sys.stderr.write("HTTP 502: Bad Gateway\n")
    sys.exit(1)

def option(name):
    return args[args.index(name) + 1] if name in args else None

def reply(value):
    # Raw UTF-8, as the real gh writes it: ASCII escapes would hide decoding bugs.
    data = b"\x81\x8d" if state.get("invalid_bytes") else json.dumps(value, ensure_ascii=False).encode("utf-8")
    sys.stdout.buffer.write(data + b"\n")
    sys.exit(0)

if args[:2] in (["pr", "view"], ["issue", "view"]):
    item = state[args[0] + "s"].get(f"{option('--repo')}#{args[2]}")
    if item is None:
        sys.stderr.write("not found\n")
        sys.exit(1)
    reply(item)
if args[:2] == ["pr", "list"]:
    reply(state.get("merged_branches", {}).get(option("--head"), []))
if args[:2] == ["issue", "list"]:
    reply(state.get("issue_titles", []))
sys.stderr.write("unsupported fake gh call\n")
sys.exit(1)
'''


def digest(body):
    return hashlib.sha256(body.replace("\r\n", "\n").strip("\n").encode("utf-8")).hexdigest()


def deliveries(*rows, identity=True):
    header = "| Delivery | Branch | PR title | Tasks |" + (" PR identity |" if identity else "")
    separator = "| --- | --- | --- | --- |" + (" --- |" if identity else "")
    return "\n".join(["## Deliveries", "", header, separator, *rows, ""])


def plan(status="done", deliveries_text="", progress=""):
    return "\n".join([
        "# Example implementation plan", "",
        f"- **Plan status:** {status}", "",
        deliveries_text,
        "## Progress", "",
        "| Task | Effort | Status | Commit | Verification | Notes |",
        "| --- | --- | --- | --- | --- | --- |",
        f"| 1 | standard | done | abc1234 | passed | {progress} |", "",
        "## Tasks", "",
    ])


def merged_pr(number, branch, sha, base="main", **changes):
    pr = {"number": number, "state": "MERGED", "url": f"https://github.com/{REPO}/pull/{number}",
          "headRefName": branch, "headRefOid": sha, "baseRefName": base}
    pr.update(changes)
    return pr


class Project:
    def __init__(self, directory):
        self.directory = Path(directory)
        self.root = self.directory / "project"
        self.local = self.root / "local-docs"
        self.bin = self.directory / "bin"
        self.state_path = self.directory / "gh-state.json"
        self.log_path = self.directory / "gh-log.jsonl"
        config = self.directory / "gitconfig"
        config.write_text("", encoding="utf-8")
        self.env = {key: value for key, value in os.environ.items() if not key.startswith(("GIT_", "GH_"))}
        self.env.update(GIT_CONFIG_GLOBAL=str(config), GIT_CONFIG_NOSYSTEM="1",
                        FAKE_GH_STATE=str(self.state_path), FAKE_GH_LOG=str(self.log_path),
                        PYTHONDONTWRITEBYTECODE="1")
        self.bin.mkdir()
        script = self.bin / "fake_gh.py"
        script.write_text(FAKE_GH, encoding="utf-8")
        if os.name == "nt":
            (self.bin / "gh.cmd").write_text(f'@"{sys.executable}" "{script}" %*\r\n', encoding="ascii")
        else:
            launcher = self.bin / "gh"
            launcher.write_text(f'#!/bin/sh\nexec "{sys.executable}" "{script}" "$@"\n', encoding="ascii")
            launcher.chmod(launcher.stat().st_mode | stat.S_IEXEC)
        self.env["PATH"] = str(self.bin) + os.pathsep + self.env.get("PATH", "")
        subprocess.run(["git", "init", "-q", str(self.root)], env=self.env, check=True)
        (self.root / ".gitignore").write_text("local-docs/\n", encoding="utf-8")
        for bucket in ("execution", "issues", "keep", "tmp"):
            (self.local / bucket).mkdir(parents=True)
        self.state = {"prs": {}, "issues": {}}

    def write(self, relative, text, newline="\n"):
        path = self.local / relative
        with open(path, "w", encoding="utf-8", newline=newline) as handle:
            handle.write(text)
        return path

    def files(self):
        return {path.relative_to(self.local).as_posix(): path.read_bytes()
                for path in sorted(self.local.rglob("*")) if path.is_file()}

    def calls(self):
        if not self.log_path.exists():
            return []
        return [json.loads(line) for line in self.log_path.read_text(encoding="utf-8").splitlines()]

    def run(self, *args):
        self.state_path.write_text(json.dumps(self.state), encoding="utf-8")
        completed = subprocess.run([sys.executable, str(CHECK), str(self.root), *args],
                                   env=self.env, capture_output=True, text=True)
        return completed.returncode, completed.stdout.replace(str(self.root), "<root>") + completed.stderr


class LocalDocsTest(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.mkdtemp(prefix="local-docs-")
        self.addCleanup(remove_tree, self.temporary)
        self.project = Project(self.temporary)

    # Plans

    def add_merged_plan(self, name="merged.md"):
        rows = [
            f"| 1 | `feat/one` | `feat: one` | 1 | `{REPO}#11@{SHA_A} -> main` |",
            f"| 2 | fix/two | `fix: two` | 2 | {REPO}#12@{SHA_B} -> main |",
        ]
        self.project.state["prs"][f"{REPO}#11"] = merged_pr(11, "feat/one", SHA_A)
        self.project.state["prs"][f"{REPO}#12"] = merged_pr(12, "fix/two", SHA_B)
        return self.project.write(f"execution/{name}", plan(deliveries_text=deliveries(*rows)))

    def assertPreserved(self, path, output, reason):
        self.assertTrue(path.exists(), output)
        self.assertIn(f"UNVERIFIED local-docs/{path.parent.name}/{path.name}: ", output)
        self.assertIn(reason, output)

    def test_unquoted_pending_delivery_keeps_the_plan(self):
        # Audit reproduction: the second, unbackticked row has no merged PR.
        project = self.project
        project.state["merged_branches"] = {"merged-branch": [{"number": 1}]}
        path = project.write("execution/pending.md", plan(deliveries_text=deliveries(
            "| 1 | `merged-branch` | title | 1 |", "| 2 | pending-other | title | 2 |", identity=False)))
        before = path.read_bytes()
        code, output = project.run("--fix")
        self.assertEqual(code, 1, output)
        self.assertPreserved(path, output, "no recorded PR identity")
        self.assertEqual(path.read_bytes(), before)

    def test_fully_proven_plan_is_deleted(self):
        path = self.add_merged_plan()
        code, output = self.project.run("--fix")
        self.assertEqual(code, 0, output)
        self.assertIn("DELETE local-docs/execution/merged.md:", output)
        self.assertFalse(path.exists())

    def test_legacy_progress_notes_identity_is_accepted(self):
        project = self.project
        project.state["prs"][f"{REPO}#7"] = merged_pr(7, "feat/legacy", SHA_A)
        path = project.write("execution/legacy.md", plan(
            deliveries_text=deliveries("| 1 | `feat/legacy` | `feat: legacy` | 1 |", identity=False),
            progress=f"Delivery 1 = {REPO}#7@{SHA_A} -> main"))
        code, output = project.run("--fix")
        self.assertEqual(code, 0, output)
        self.assertFalse(path.exists())

    def test_conflicting_identities_keep_the_plan(self):
        project = self.project
        project.state["prs"][f"{REPO}#7"] = merged_pr(7, "feat/x", SHA_A)
        path = project.write("execution/conflict.md", plan(
            deliveries_text=deliveries(f"| 1 | `feat/x` | `feat: x` | 1 | {REPO}#7@{SHA_A} -> main |"),
            progress=f"Delivery 1 = {REPO}#8@{SHA_B} -> main"))
        code, output = project.run("--fix")
        self.assertPreserved(path, output, "ambiguous PR identity")

    def test_reused_branch_keeps_the_plan(self):
        project = self.project
        # An old merged PR exists on the branch, but the recorded PR is a newer open one.
        project.state["merged_branches"] = {"feat/reused": [{"number": 3}]}
        project.state["prs"][f"{REPO}#9"] = merged_pr(9, "feat/reused", SHA_B, state="OPEN")
        path = project.write("execution/reused.md", plan(deliveries_text=deliveries(
            f"| 1 | `feat/reused` | `feat: reused` | 1 | {REPO}#9@{SHA_B} -> main |")))
        code, output = project.run("--fix")
        self.assertPreserved(path, output, "is OPEN")
        legacy = project.write("execution/legacy-reused.md", plan(deliveries_text=deliveries(
            "| 1 | `feat/reused` | `feat: reused` | 1 |", identity=False)))
        code, output = project.run("--fix")
        self.assertPreserved(legacy, output, "no recorded PR identity")

    def test_head_or_base_mismatch_keeps_the_plan(self):
        project = self.project
        project.state["prs"][f"{REPO}#4"] = merged_pr(4, "feat/x", SHA_B)
        path = project.write("execution/moved.md", plan(deliveries_text=deliveries(
            f"| 1 | `feat/x` | `feat: x` | 1 | {REPO}#4@{SHA_A} -> main |")))
        self.assertPreserved(path, project.run("--fix")[1], "head")
        project.state["prs"][f"{REPO}#4"] = merged_pr(4, "feat/x", SHA_A, baseRefName="develop")
        self.assertPreserved(path, project.run("--fix")[1], "base")
        project.state["prs"][f"{REPO}#4"] = merged_pr(4, "feat/other", SHA_A)
        self.assertPreserved(path, project.run("--fix")[1], "branch")

    def test_malformed_deliveries_keep_the_plan(self):
        project = self.project
        cases = {
            "cells.md": deliveries("| 1 | `feat/x` | title | 1 |", "| 2 | `feat/y` | title |", identity=False),
            "duplicate-id.md": deliveries("| 1 | `feat/x` | t | 1 |", "| 1 | `feat/y` | t | 2 |", identity=False),
            "duplicate-branch.md": deliveries("| 1 | `feat/x` | t | 1 |", "| 2 | `feat/x` | t | 2 |", identity=False),
            "invalid-branch.md": deliveries("| 1 | `feat x` | t | 1 |", identity=False),
            "two-sections.md": deliveries("| 1 | `feat/x` | t | 1 |", identity=False) * 2,
            "bad-identity.md": deliveries("| 1 | `feat/x` | t | 1 | acme/app#7 |"),
            "no-branch-column.md": "## Deliveries\n\n| Delivery | Name |\n| --- | --- |\n| 1 | `feat/x` |\n",
        }
        paths = {name: project.write(f"execution/{name}", plan(deliveries_text=text)) for name, text in cases.items()}
        before = project.files()
        code, output = project.run("--fix")
        self.assertEqual(code, 1, output)
        for name, path in paths.items():
            self.assertIn(f"UNVERIFIED local-docs/execution/{name}:", output)
        self.assertEqual(project.files(), before)

    def test_api_failure_keeps_everything(self):
        self.add_merged_plan()
        self.add_receipt_draft("posted.md")
        self.project.state["fail"] = True
        before = self.project.files()
        code, output = self.project.run("--fix")
        self.assertEqual(code, 1, output)
        self.assertEqual(self.project.files(), before)
        self.assertEqual(output.count("GitHub CLI unavailable or query failed"), 2, output)

    def test_unfinished_plan_is_not_queried(self):
        path = self.project.write("execution/active.md", plan(status="in progress", deliveries_text=deliveries(
            "| 1 | `feat/x` | t | 1 |", identity=False)))
        code, output = self.project.run("--fix")
        self.assertEqual(code, 0, output)
        self.assertTrue(path.exists())
        self.assertEqual(self.project.calls(), [])

    # Issue drafts

    def add_receipt_draft(self, name, title="Check sign-up on mobile", body="### Goal\n\nWorks.\n",
                          tracker="none", remote_title=None, remote_body=None, project_items=None,
                          number=21, newline="\n"):
        receipt = f"<!-- issue: {REPO}#{number} sha256={digest(body)} tracker={tracker} -->"
        path = self.project.write(f"issues/{name}", f"<!-- title: {title} -->\n{receipt}\n{body}", newline)
        self.project.state["issues"][f"{REPO}#{number}"] = {
            "number": number, "url": f"https://github.com/{REPO}/issues/{number}",
            "title": title if remote_title is None else remote_title,
            "body": body.strip("\n") if remote_body is None else remote_body,
            "projectItems": project_items if project_items is not None else [],
        }
        return path

    def test_title_only_draft_with_reused_title_is_kept(self):
        # Audit reproduction: an existing issue with the same title is not this draft.
        project = self.project
        project.state["issue_titles"] = [{"title": "Posted draft"}]
        path = project.write("issues/new.md", "<!-- title: Posted draft -->\n### Goal\n\nNew work.\n")
        before = path.read_bytes()
        code, output = project.run("--fix")
        self.assertEqual(code, 0, output)
        self.assertEqual(path.read_bytes(), before)
        self.assertEqual(project.calls(), [])

    def test_verified_draft_is_deleted(self):
        plain = self.add_receipt_draft("plain.md")
        tracked = self.add_receipt_draft("tracked.md", number=22, tracker="done",
                                         project_items=[{"title": "Team board"}])
        windows = self.add_receipt_draft("windows.md", number=23, newline="\r\n")
        code, output = self.project.run("--fix")
        self.assertEqual(code, 0, output)
        for path in (plain, tracked, windows):
            self.assertFalse(path.exists(), output)

    def test_accented_draft_is_deleted(self):
        path = self.add_receipt_draft("accented.md", title="Revisi\u00f3n m\u00f3vil \u2192 \u00cdndice",
                                      body="### Objetivo\n\nFunciona en espa\u00f1ol \u201cya\u201d.\n")
        code, output = self.project.run("--fix")
        self.assertEqual(code, 0, output)
        self.assertFalse(path.exists(), output)

    def test_undecodable_github_reply_keeps_the_draft(self):
        path = self.add_receipt_draft("draft.md")
        self.project.state["invalid_bytes"] = True
        code, output = self.project.run("--fix")
        self.assertEqual(code, 1, output)
        self.assertIn("UNVERIFIED local-docs/issues/draft.md: GitHub CLI unavailable or query failed", output)
        self.assertTrue(path.exists())

    # Deletion

    def add_old_tmp(self, relative):
        path = self.project.write(relative, "old\n")
        entry = self.project.local / "tmp" / Path(relative).parts[1]
        old = time.time() - 10 * 24 * 60 * 60
        for item in {path, entry}:
            os.utime(item, (old, old))
        return path, entry

    def test_read_only_files_are_deleted(self):
        (self.project.local / "tmp" / "clone").mkdir()
        nested, tree = self.add_old_tmp("tmp/clone/object.txt")
        single, _ = self.add_old_tmp("tmp/single.txt")
        for path in (nested, single):
            path.chmod(stat.S_IREAD)
        code, output = self.project.run("--fix")
        self.assertEqual(code, 0, output)
        self.assertFalse(tree.exists())
        self.assertFalse(single.exists())

    def test_failed_deletion_is_reported_and_the_rest_continue(self):
        locked, _ = self.add_old_tmp("tmp/a-locked.txt")
        free, _ = self.add_old_tmp("tmp/b-free.txt")
        spec = importlib.util.spec_from_file_location("check_local_docs", CHECK)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        remove = module.remove

        def fail_locked(path):
            if path.name == locked.name:
                raise PermissionError("in use")
            remove(path)

        check = module.Check(self.project.root, True)
        output = io.StringIO()
        with mock.patch.object(module, "remove", fail_locked), contextlib.redirect_stdout(output):
            check.inspect(self.project.local)
        self.assertIn("FINDING local-docs/tmp/a-locked.txt: could not delete: in use", output.getvalue())
        self.assertEqual(check.remaining, 1)
        self.assertTrue(locked.exists())
        self.assertFalse(free.exists())

    def test_names_outside_the_console_encoding_are_reported(self):
        self.project.write("tmp-\u2192.txt", "stray\n")
        self.project.env["PYTHONIOENCODING"] = "cp1252"
        code, output = self.project.run()
        self.assertEqual(code, 1, output)
        self.assertIn("FINDING local-docs/tmp-\\u2192.txt:", output)

    def test_unproven_drafts_are_kept(self):
        project = self.project
        paths = {
            "pending tracker": self.add_receipt_draft("pending.md", number=31, tracker="pending"),
            "tracker readback": self.add_receipt_draft("no-items.md", number=32, tracker="done"),
            "title differs": self.add_receipt_draft("title.md", number=33, remote_title="Another title"),
            "body differs": self.add_receipt_draft("body.md", number=34, remote_body="### Goal\n\nEdited."),
            "issue not found": self.add_receipt_draft("missing.md", number=35),
        }
        del project.state["issues"][f"{REPO}#35"]
        stale = self.add_receipt_draft("stale.md", number=36)
        stale.write_text(stale.read_text(encoding="utf-8") + "Edited after posting.\n", encoding="utf-8")
        paths["local draft changed"] = stale
        malformed = project.write("issues/malformed.md", "<!-- title: T -->\n<!-- issue: acme/app#x -->\nBody\n")
        paths["malformed issue receipt"] = malformed
        before = project.files()
        code, output = project.run("--fix")
        self.assertEqual(code, 1, output)
        self.assertEqual(project.files(), before)
        for reason, path in paths.items():
            self.assertIn(f"UNVERIFIED local-docs/issues/{path.name}: ", output)
        self.assertIn("retry against acme/app#31", output)

    def test_draft_digest_matches_the_receipt_rule(self):
        path = self.project.write("issues/draft.md", "<!-- title: T -->\r\n### Goal\r\n\r\nBody\r\n", "")
        completed = subprocess.run([sys.executable, str(CHECK), "--draft-digest", str(path)],
                                   env=self.project.env, capture_output=True, text=True)
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(completed.stdout.strip(), digest("### Goal\n\nBody\n"))

    # Modes

    def test_report_and_fix_classify_identically(self):
        self.add_merged_plan()
        self.add_receipt_draft("posted.md")
        self.add_receipt_draft("pending.md", number=40, tracker="pending")
        self.project.write("execution/pending.md", plan(deliveries_text=deliveries(
            "| 1 | `feat/x` | t | 1 |", identity=False)))
        before = self.project.files()
        report_code, report = self.project.run()
        self.assertEqual(self.project.files(), before)
        fix_code, fixed = self.project.run("--fix")
        self.assertEqual(report, fixed)
        self.assertEqual((report_code, fix_code), (1, 1))
        self.assertNotEqual(self.project.files(), before)

    def test_cleanup_is_idempotent(self):
        self.add_merged_plan()
        self.add_receipt_draft("posted.md")
        first_code, first = self.project.run("--fix")
        self.assertIn("DELETE local-docs/", first)
        after_first = self.project.files()
        second_code, second = self.project.run("--fix")
        self.assertNotIn("DELETE local-docs/", second)
        self.assertEqual((first_code, second_code), (0, 0))
        self.assertEqual(self.project.files(), after_first)

    def test_plan_path_never_deletes(self):
        self.add_merged_plan()
        before = self.project.files()
        code, output = self.project.run("--fix", "--plan-path", "local-docs/execution/new.md")
        self.assertEqual(code, 2, output)
        self.assertEqual(self.project.files(), before)
        # Report mode lists the deletable plan (exit 1) but deletes nothing.
        code, output = self.project.run("--plan-path", "local-docs/execution/new.md")
        self.assertEqual(code, 1, output)
        self.assertIn("DELETE local-docs/execution/merged.md:", output)
        self.assertEqual(self.project.files(), before)

    def test_no_title_search_or_branch_search_remains(self):
        self.add_merged_plan()
        self.add_receipt_draft("posted.md")
        self.project.run("--fix")
        self.assertTrue(self.project.calls())
        for call in self.project.calls():
            self.assertIn(call[:2], (["pr", "view"], ["issue", "view"]), call)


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
