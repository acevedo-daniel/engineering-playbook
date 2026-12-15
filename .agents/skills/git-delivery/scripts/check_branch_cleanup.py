"""Decide whether a merged delivery branch may be cleaned up, without changing anything.

Usage, from this directory:

    python check_branch_cleanup.py --repo PATH --remote NAME --base BRANCH --branch BRANCH --pr NUMBER

Reads Git refs and worktrees in PATH and pull request metadata from the GitHub CLI
context of that repository. It never fetches, switches, merges, or deletes. Run
`git fetch --prune NAME` first so the remote-tracking refs are current.

Prints one JSON object. Exit codes:
  0 = eligible for cleanup, or already clean
  1 = preserved: work or state that cleanup must keep
  2 = unavailable or inconsistent evidence
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote

ELIGIBLE, PRESERVED, UNAVAILABLE = 0, 1, 2
SHA = re.compile(r"[0-9a-f]{40}|[0-9a-f]{64}")
GITHUB_REMOTE = re.compile(r"github\.com[:/](?P<owner>[^/]+)/(?P<name>[^/]+?)(?:\.git)?/?$", re.I)


class Stop(Exception):
    def __init__(self, code, reason):
        super().__init__(reason)
        self.code = code
        self.reason = reason


class Checker:
    def __init__(self, args):
        self.args = args
        self.repo = Path(args.repo)
        self.environment = dict(os.environ, GIT_OPTIONAL_LOCKS="0", GIT_TERMINAL_PROMPT="0",
                                GH_PROMPT_DISABLED="1", GH_NO_UPDATE_NOTIFIER="1")
        self.result = {
            "decision": None,
            "reason": None,
            "repo": None,
            "remote": args.remote,
            "base": args.base,
            "branch": args.branch,
            "pr": args.pr,
            "expected_head": None,
            "merge_sha": None,
            "base_state": None,
            "switch_to_base_first": False,
            "refs": {},
        }

    def run(self, tool, *arguments, allowed=(0,)):
        executable = shutil.which(tool)
        if executable is None:
            raise Stop(UNAVAILABLE, f"{tool} is not available on PATH")
        completed = subprocess.run([executable, *arguments], cwd=self.repo, env=self.environment,
                                   capture_output=True, text=True, encoding="utf-8",
                                   errors="replace", stdin=subprocess.DEVNULL)
        if completed.returncode not in allowed:
            detail = (completed.stderr or completed.stdout).strip().splitlines()
            raise Stop(UNAVAILABLE, f"{tool} {arguments[0]} failed: {detail[-1] if detail else completed.returncode}")
        return completed

    def git(self, *arguments, allowed=(0,)):
        return self.run("git", *arguments, allowed=allowed)

    def gh_json(self, *arguments):
        output = self.run("gh", *arguments).stdout
        try:
            return json.loads(output)
        except ValueError:
            raise Stop(UNAVAILABLE, f"gh {arguments[0]} returned invalid JSON") from None

    def ref(self, name):
        completed = self.git("rev-parse", "--verify", "--quiet", f"{name}^{{commit}}", allowed=(0, 1))
        return completed.stdout.strip() if completed.returncode == 0 else None

    def is_ancestor(self, commit, target):
        completed = self.git("merge-base", "--is-ancestor", commit, target, allowed=(0, 1, 128))
        if completed.returncode == 128:
            raise Stop(UNAVAILABLE, f"commit {commit} is not available locally")
        return completed.returncode == 0

    def config(self, key):
        completed = self.git("config", "--get", key, allowed=(0, 1))
        return completed.stdout.strip() if completed.returncode == 0 else None

    def worktrees(self):
        checkouts = {}
        current = None
        for line in self.git("worktree", "list", "--porcelain").stdout.splitlines():
            if line.startswith("worktree "):
                current = line[len("worktree "):]
            elif line.startswith("branch refs/heads/") and current is not None:
                checkouts[line[len("branch refs/heads/"):]] = current
        return checkouts

    def check(self):
        args = self.args
        if not self.repo.is_dir():
            raise Stop(UNAVAILABLE, "repository path does not exist")
        toplevel = self.git("rev-parse", "--show-toplevel").stdout.strip()
        if args.pr <= 0:
            raise Stop(UNAVAILABLE, "PR number must be positive")
        for name in (args.branch, args.base):
            if self.git("check-ref-format", "--branch", name, allowed=(0, 1, 128)).returncode != 0:
                raise Stop(UNAVAILABLE, f"invalid branch name: {name}")
        remote_url = self.git("remote", "get-url", args.remote, allowed=(0, 2, 128))
        if remote_url.returncode != 0:
            raise Stop(UNAVAILABLE, f"remote {args.remote} is not configured")
        remote_url = remote_url.stdout.strip()

        repository = self.gh_json("repo", "view", "--json", "nameWithOwner,defaultBranchRef")
        name_with_owner = str(repository.get("nameWithOwner") or "")
        default_branch = str((repository.get("defaultBranchRef") or {}).get("name") or "")
        if not name_with_owner or not default_branch:
            raise Stop(UNAVAILABLE, "GitHub CLI did not identify the repository")
        self.result["repo"] = name_with_owner
        remote_match = GITHUB_REMOTE.search(remote_url)
        if remote_match and f"{remote_match['owner']}/{remote_match['name']}".lower() != name_with_owner.lower():
            raise Stop(UNAVAILABLE, f"remote {args.remote} is not {name_with_owner}")

        pr = self.gh_json("pr", "view", str(args.pr), "--json",
                          "number,state,url,headRefName,headRefOid,baseRefName,mergeCommit,isCrossRepository")
        url = str(pr.get("url") or "")
        pr_repo = re.search(r"/([^/]+/[^/]+)/pull/(\d+)$", url)
        if pr.get("number") != args.pr or not pr_repo or int(pr_repo.group(2)) != args.pr:
            raise Stop(UNAVAILABLE, "PR metadata does not match the requested number")
        if pr_repo.group(1).lower() != name_with_owner.lower():
            raise Stop(UNAVAILABLE, f"PR #{args.pr} belongs to {pr_repo.group(1)}, not {name_with_owner}")
        if pr.get("isCrossRepository") is not False:
            raise Stop(UNAVAILABLE, "PR head is in a fork or its origin is unknown")
        if pr.get("headRefName") != args.branch:
            raise Stop(UNAVAILABLE, f"PR head branch is {pr.get('headRefName')!r}, not {args.branch!r}")
        if pr.get("baseRefName") != args.base:
            raise Stop(UNAVAILABLE, f"PR base is {pr.get('baseRefName')!r}, not {args.base!r}")
        head = str(pr.get("headRefOid") or "")
        if not SHA.fullmatch(head):
            raise Stop(UNAVAILABLE, "PR head SHA is missing")
        self.result["expected_head"] = head
        state = pr.get("state")
        if state in ("OPEN", "CLOSED"):
            raise Stop(PRESERVED, f"PR #{args.pr} is {state.lower()}, not merged")
        if state != "MERGED":
            raise Stop(UNAVAILABLE, f"PR state is {state!r}")
        merge_sha = str((pr.get("mergeCommit") or {}).get("oid") or "")
        if not SHA.fullmatch(merge_sha):
            raise Stop(UNAVAILABLE, "merged PR has no merge commit")
        self.result["merge_sha"] = merge_sha

        remote_base = self.ref(f"refs/remotes/{args.remote}/{args.base}")
        if remote_base is None:
            raise Stop(UNAVAILABLE, f"{args.remote}/{args.base} is not fetched")
        if not self.is_ancestor(merge_sha, remote_base):
            raise Stop(UNAVAILABLE, f"merge commit is not in {args.remote}/{args.base}; fetch the base first")

        active = self.gh_json("pr", "list", "--head", args.branch, "--state", "open", "--json", "number")
        if not isinstance(active, list):
            raise Stop(UNAVAILABLE, "open PR list is not a JSON array")
        if active:
            numbers = ", ".join(f"#{row.get('number')}" for row in active if isinstance(row, dict))
            raise Stop(PRESERVED, f"branch has an open PR: {numbers}")

        if args.branch in {args.base, default_branch}:
            raise Stop(PRESERVED, "the branch is the base or default branch")
        upstream_remote = self.config(f"branch.{args.branch}.remote")
        upstream_merge = self.config(f"branch.{args.branch}.merge")
        if upstream_remote not in (None, args.remote) or upstream_merge not in (None, f"refs/heads/{args.branch}"):
            raise Stop(UNAVAILABLE, "the local branch tracks a different remote branch")

        local_base = self.ref(f"refs/heads/{args.base}")
        if local_base is None:
            self.result["base_state"] = "absent"
        elif local_base == remote_base:
            self.result["base_state"] = "current"
        elif self.is_ancestor(local_base, remote_base):
            self.result["base_state"] = "fast-forward"
        else:
            self.result["base_state"] = "diverged"
            raise Stop(PRESERVED, f"local {args.base} has diverged from {args.remote}/{args.base}")

        local = self.ref(f"refs/heads/{args.branch}")
        remote = self.ref(f"refs/remotes/{args.remote}/{args.branch}")
        refs = self.result["refs"]
        refs["local"] = {"ref": f"refs/heads/{args.branch}", "sha": local, "eligible": False,
                         "delete": None, "reason": "absent" if local is None else None}
        refs["remote"] = {"ref": f"refs/remotes/{args.remote}/{args.branch}", "sha": remote,
                          "eligible": False, "delete": None, "reason": "absent" if remote is None else None}
        if local is None and remote is None:
            self.result["decision"] = "clean"
            self.result["reason"] = "the merged branch is already removed"
            return ELIGIBLE

        preserved = []
        for side, sha in (("local", local), ("remote", remote)):
            if sha is not None and sha != head:
                refs[side]["reason"] = "tip differs from the merged PR head"
                preserved.append(f"{side} tip differs from the merged PR head")
        if remote is not None:
            protection = self.gh_json("api", f"repos/{name_with_owner}/branches/{quote(args.branch, safe='/')}")
            if not isinstance(protection, dict) or protection.get("protected") is not False:
                refs["remote"]["reason"] = "protected or protection unknown"
                preserved.append("the remote branch is protected or its protection is unknown")
        if local is not None:
            checkout = self.worktrees().get(args.branch)
            if checkout is not None:
                if not same_path(checkout, toplevel):
                    refs["local"]["reason"] = f"checked out in another worktree: {checkout}"
                    preserved.append("the branch is checked out in another worktree")
                elif self.git("status", "--porcelain", "--untracked-files=normal").stdout.strip():
                    refs["local"]["reason"] = "checked out with uncommitted changes"
                    preserved.append("the branch is checked out with uncommitted changes")
                elif self.result["base_state"] == "absent":
                    refs["local"]["reason"] = f"checked out and local {args.base} is absent"
                    preserved.append(f"the branch is checked out and local {args.base} is absent")
                else:
                    self.result["switch_to_base_first"] = True
        if preserved:
            raise Stop(PRESERVED, "; ".join(preserved))

        if local is not None:
            refs["local"].update(eligible=True, reason="matches the merged PR head",
                                 delete="safe" if self.is_ancestor(local, remote_base) else "guarded")
        if remote is not None:
            refs["remote"].update(eligible=True, reason="matches the merged PR head", delete="guarded")
        self.result["decision"] = "eligible"
        self.result["reason"] = "every existing branch ref matches the merged PR head"
        return ELIGIBLE


def same_path(first, second):
    try:
        return os.path.normcase(Path(first).resolve()) == os.path.normcase(Path(second).resolve())
    except OSError:
        return False


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Read-only check that a merged delivery branch may be cleaned up. "
                    "Exit 0 = eligible or already clean, 1 = preserved, 2 = unavailable or inconsistent evidence.")
    parser.add_argument("--repo", required=True, help="path to the repository worktree")
    parser.add_argument("--remote", required=True, help="remote that holds the delivery branch, e.g. origin")
    parser.add_argument("--base", required=True, help="base branch the PR merged into")
    parser.add_argument("--branch", required=True, help="exact local delivery branch name")
    parser.add_argument("--pr", required=True, type=int, help="pull request number")
    args = parser.parse_args(argv)
    checker = Checker(args)
    try:
        code = checker.check()
    except Stop as stop:
        code = stop.code
        checker.result["decision"] = "preserve" if code == PRESERVED else "unavailable"
        checker.result["reason"] = stop.reason
    print(json.dumps(checker.result, indent=2, sort_keys=True))
    return code


if __name__ == "__main__":
    sys.exit(main())
