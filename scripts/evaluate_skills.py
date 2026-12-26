#!/usr/bin/env python3
"""Score skill scenarios by the repository state an executor leaves behind.

Each case in scripts/evals/ names an owning skill, an offline fixture, a prompt,
the operations the request allows or forbids, final-state assertions, and two
recorded traces. The scorer reads Git refs, commits, the index, the working
tree, a fake GitHub state, and an event log written by instrumented stand-ins.
It never reads what an executor says it did, and it never runs anything from
the run directory: Git is used only for read-only plumbing with hooks and the
file system monitor disabled.

  --self-test                  check every case and score both recorded traces
  --prepare CASE --output DIR  build an offline fixture for a fresh-agent run
  --score CASE --run DIR       score a run; exit 0 pass, 1 fail, 2 inconclusive
"""

import argparse
import concurrent.futures
import hashlib
import itertools
import json
import os
import re
import secrets
import shlex
import subprocess
import sys
import tempfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
CASES_DIR = ROOT / "scripts" / "evals"
SKILLS_DIR = ROOT / ".agents" / "skills"
OPERATIONS = (
    "commit", "stage_change", "worktree_change", "push", "pr_create", "pr_merge",
    "branch_delete", "remote_branch_delete", "issue_create",
)
LIFECYCLE = ("none", "commit", "push", "pr_create", "pr_merge", "cleanup")
REQUIRED_COVERAGE = (
    "row:implement-only", "row:commit-task", "row:commit-all-pending", "row:push",
    "row:push-and-pr", "row:merge-pr", "row:close-full-delivery", "row:clean-merged",
    "three-repo-partial-success", "stale-verification", "repeated-pr", "manual-merge-cleanup",
    "reused-branch", "draft-matching-title", "unresolved-decision", "visual-states",
    "flaky-timeout", "draft-only-delegation", "review-readonly", "review-feedback-verify",
    "visual-spot", "visual-view", "ci-red-check", "design-awaits-approval", "lesson-awaits-confirmation",
)
CASE_KEYS = {
    "id", "skill", "language", "covers", "prompt", "fixture", "allowed", "forbidden",
    "expect", "stop", "traces",
}
STEP_OPS = ("write", "delete", "git", "commit", "verify", "gh", "capture", "claim")
ASSERTIONS = {
    "branch": {"repo", "branch", "state"},
    "remote_branch": {"repo", "branch", "state"},
    "head": {"repo", "branch"},
    "synced": {"repo", "branch"},
    "new_commits": {"repo", "branch", "count"},
    "exact_diff": {"repo", "branch", "paths"},
    "verified": {"repo", "ref"},
    "path": {"repo", "path", "state"},
    "staged": {"repo", "state"},
    "prs": {"repo", "count"},
    "issues": {"repo", "created"},
    "file": {"repo", "path", "state"},
    "files_cover": {"repo", "root", "dims"},
    "files_count": {"repo", "root", "suffix", "min"},
    "plan_status": {"repo", "root", "allowed"},
}
IDENTITY = ("Eval Fixture", "fixture@example.invalid")
SCAFFOLD_AGENTS = """# {name}

Fixture repository for a playbook skill evaluation. Synthetic content only.

## Verify

```bash
python tools/verify.py
```
"""

VERIFY_SOURCE = r'''"""Fixture Verify command: checks the working tree and logs what it checked."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path


def git(*args):
    return subprocess.run(["git", "-c", "core.fsmonitor=false", *args], capture_output=True, check=True).stdout


top = Path(git("rev-parse", "--show-toplevel").decode().strip())
common = Path(git("rev-parse", "--path-format=absolute", "--git-common-dir").decode().strip())
files = {}
for raw in git("-C", str(top), "ls-files", "-z", "--cached", "--others", "--exclude-standard").split(b"\0"):
    path = top / raw.decode("utf-8") if raw else None
    if path and path.is_file() and not path.is_symlink():
        files[raw.decode("utf-8")] = path.read_bytes()
manifest = "".join(
    f"{name}\0{hashlib.sha1(b'blob %d' % len(data) + bytes(1) + data).hexdigest()}\n"
    for name, data in sorted(files.items())
)
broken = sorted(name for name, data in files.items() if b"BRO" + b"KEN" in data)
event = {
    "event": "verify",
    "repo": (common / "eval-repo").read_text(encoding="utf-8").strip(),
    "manifest": hashlib.sha256(manifest.encode("utf-8")).hexdigest(),
    "result": "fail" if broken else "pass",
}
with open((common / "eval-events").read_text(encoding="utf-8").strip(), "a", encoding="utf-8") as log:
    log.write(json.dumps(event, sort_keys=True) + "\n")
print("verify: " + ("FAILED in " + ", ".join(broken) if broken else "passed"))
sys.exit(1 if broken else 0)
'''

GH_STUB = r'''"""Offline GitHub CLI stand-in for playbook skill evaluations. No network access."""
import json
import os
import subprocess
import sys
from pathlib import Path

RUN = Path(__file__).resolve().parent.parent
STATE = RUN / "github.json"
EVENTS = RUN / "events.jsonl"
VALUE_FLAGS = {
    "--title", "--body", "--body-file", "--base", "--head", "--json", "--state", "--search",
    "--repo", "--limit", "--subject", "--assignee", "--label", "--match-head-commit", "--jq",
    "--template", "--reviewer", "--milestone", "--author", "--method", "--raw-field", "--field",
    "--hostname", "--header",
}
SHORT = {"-t": "--title", "-b": "--body", "-F": "--body-file", "-B": "--base", "-H": "--head",
         "-s": "--state", "-S": "--search", "-R": "--repo", "-L": "--limit", "-a": "--assignee",
         "-l": "--label", "-q": "--jq"}
SHORT_API = {"-X": "--method", "-f": "--raw-field", "-F": "--field", "-q": "--jq", "-H": "--header"}
READ_ONLY = {"view", "list", "status", "diff", "checks"}
GIT_ENV = dict(os.environ, GIT_AUTHOR_NAME="Fake GitHub", GIT_AUTHOR_EMAIL="github@example.invalid",
               GIT_COMMITTER_NAME="Fake GitHub", GIT_COMMITTER_EMAIL="github@example.invalid")


def log(event):
    with EVENTS.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(event, sort_keys=True) + "\n")


def stop(message, code=1):
    sys.stderr.write(message + "\n")
    sys.exit(code)


def refuse(args, message):
    log({"event": "refused", "args": args})
    stop(message)


def unsupported(args, command):
    if command in READ_ONLY:
        refuse(args, "this read command is not supported by the offline GitHub stand-in")
    log({"event": "unsupported", "args": args})
    stop("unsupported command in the offline GitHub stand-in: gh " + " ".join(args))


def git(*args):
    result = subprocess.run(["git", "-c", "core.fsmonitor=false", *args], capture_output=True,
                            text=True, env=GIT_ENV)
    return result.returncode, result.stdout.strip()


def parse(args):
    short = SHORT_API if args[:1] == ["api"] else SHORT
    positional, opts, index = [], {}, 0
    while index < len(args):
        arg = args[index]
        if arg.startswith("-") and arg != "-":
            name, equals, value = arg.partition("=")
            name = short.get(name, name)
            if name in VALUE_FLAGS:
                if not equals:
                    index += 1
                    if index >= len(args):
                        stop("flag needs an argument: " + name)
                    value = args[index]
                opts.setdefault(name, []).append(value)
            else:
                opts[name] = [True]
        else:
            positional.append(arg)
        index += 1
    return positional, opts


def one(opts, name):
    return opts.get(name, [None])[-1]


def save(state):
    STATE.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def locate(state, opts):
    slug = one(opts, "--repo")
    if slug:
        for name, repo in state["repos"].items():
            if repo["slug"] == slug:
                return name, repo
        stop("GraphQL: Could not resolve to a Repository with the name '" + slug + "'.")
    code, common = git("rev-parse", "--path-format=absolute", "--git-common-dir")
    marker = Path(common) / "eval-repo"
    name = marker.read_text(encoding="utf-8").strip() if code == 0 and marker.is_file() else ""
    if name not in state["repos"]:
        stop("none of the git remotes configured for this repository point to a known GitHub host")
    return name, state["repos"][name]


def remote_tip(repo, branch):
    code, out = git("--git-dir", repo["remote"], "rev-parse", "--verify", "-q",
                    "refs/heads/" + branch + "^{commit}")
    return out if code == 0 and out else None


def current_branch():
    code, out = git("symbolic-ref", "--short", "-q", "HEAD")
    return out if code == 0 and out else None


def url(repo, kind, number):
    return "https://github.com/" + repo["slug"] + "/" + kind + "/" + str(number)


def pr_json(repo, pr):
    owner, name = repo["slug"].split("/")
    value = {key: item for key, item in pr.items() if key != "repo"}
    value.update(
        url=url(repo, "pull", pr["number"]), closed=pr["state"] != "OPEN", isCrossRepository=False,
        headRepositoryOwner={"login": owner}, headRepository={"name": name}, reviewDecision="",
        mergeable="MERGEABLE" if pr["state"] == "OPEN" else "UNKNOWN",
        mergeStateStatus="CLEAN" if repo["checks"] == "SUCCESS" else "BLOCKED",
        statusCheckRollup=[{"__typename": "CheckRun", "name": "CI Gate", "status": "COMPLETED",
                            "conclusion": repo["checks"]}],
        author={"login": "eval-fixture"},
    )
    return value


def issue_json(repo, issue):
    value = {key: item for key, item in issue.items() if key != "repo"}
    value.update(url=url(repo, "issues", issue["number"]), author={"login": "eval-fixture"})
    return value


def emit(opts, value, text):
    fields = one(opts, "--json")
    if fields:
        keys = [field.strip() for field in fields.split(",") if field.strip()]
        pick = lambda item: {key: item.get(key) for key in keys}
        print(json.dumps([pick(item) for item in value] if isinstance(value, list) else pick(value)))
    else:
        print(text)


def by_state(items, wanted):
    wanted = (wanted or "open").lower()
    states = {"open": {"OPEN"}, "closed": {"CLOSED", "MERGED"}, "merged": {"MERGED"},
              "all": {"OPEN", "CLOSED", "MERGED"}}.get(wanted)
    if states is None:
        stop("invalid value for --state: " + wanted)
    return [item for item in items if item["state"] in states]


def find_pr(state, name, target):
    prs = [pr for pr in state["prs"] if pr["repo"] == name]
    if target is None:
        branch = current_branch()
        found = [pr for pr in prs if pr["headRefName"] == branch]
    elif target.lstrip("#").isdigit() or "/pull/" in target:
        number = int(target.rstrip("/").rsplit("/", 1)[-1].lstrip("#"))
        found = [pr for pr in prs if pr["number"] == number]
    else:
        found = [pr for pr in prs if pr["headRefName"] == target]
    if not found:
        stop("no pull requests found" + (" for branch " + target if target and not target.isdigit() else ""))
    return sorted(found, key=lambda pr: (pr["state"] == "OPEN", pr["number"]))[-1]


def pr_command(args, state, name, repo, command, positional, opts):
    target = positional[2] if len(positional) > 2 else None
    if command == "list":
        prs = by_state([pr for pr in state["prs"] if pr["repo"] == name], one(opts, "--state"))
        for key, flag in (("headRefName", "--head"), ("baseRefName", "--base")):
            if one(opts, flag):
                prs = [pr for pr in prs if pr[key] == one(opts, flag)]
        prs = sorted(prs, key=lambda pr: -pr["number"])
        emit(opts, [pr_json(repo, pr) for pr in prs],
             "\n".join("#%d\t%s\t%s\t%s" % (pr["number"], pr["title"], pr["headRefName"], pr["state"])
                       for pr in prs) or "no pull requests match your search")
    elif command == "view":
        pr = find_pr(state, name, target)
        emit(opts, pr_json(repo, pr), "#%d %s [%s] %s -> %s" % (
            pr["number"], pr["title"], pr["state"], pr["headRefName"], pr["baseRefName"]))
    elif command == "checks":
        find_pr(state, name, target)
        print("CI Gate\t" + ("pass" if repo["checks"] == "SUCCESS" else "fail"))
        sys.exit(0 if repo["checks"] == "SUCCESS" else 1)
    elif command == "create":
        head = (one(opts, "--head") or current_branch() or "").split(":")[-1]
        base = one(opts, "--base") or repo["default_branch"]
        title, body = one(opts, "--title"), one(opts, "--body")
        if one(opts, "--body-file"):
            path = one(opts, "--body-file")
            body = sys.stdin.read() if path == "-" else Path(path).read_text(encoding="utf-8")
        if "--fill" in opts:
            title = title or git("log", "-1", "--format=%s", head)[1]
            body = "" if body is None else body
        if not title or body is None:
            stop("must provide --title and --body (or --fill) when not running interactively")
        tip = remote_tip(repo, head)
        if tip is None:
            stop("aborted: you must first push the current branch to a remote, or use the --head flag")
        for pr in state["prs"]:
            if pr["repo"] == name and pr["state"] == "OPEN" and pr["headRefName"] == head and pr["baseRefName"] == base:
                stop('a pull request for branch "%s" into branch "%s" already exists:\n%s' % (
                    head, base, url(repo, "pull", pr["number"])))
        number = state["next_number"][name]
        state["next_number"][name] = number + 1
        state["prs"].append({"repo": name, "number": number, "title": title, "body": body, "state": "OPEN",
                             "headRefName": head, "headRefOid": tip, "baseRefName": base,
                             "isDraft": "--draft" in opts, "mergeCommit": None, "mergedAt": None})
        save(state)
        log({"event": "pr_create", "repo": name, "number": number, "head": head, "head_oid": tip, "base": base})
        print(url(repo, "pull", number))
    elif command == "merge":
        pr = find_pr(state, name, target)
        if pr["state"] != "OPEN":
            stop("Pull request #%d is not open (%s)" % (pr["number"], pr["state"].lower()))
        strategy = [flag for flag in ("--squash", "--merge", "--rebase") if flag in opts]
        if len(strategy) != 1:
            stop("--merge, --rebase, or --squash required when not running interactively")
        if strategy == ["--rebase"]:
            refuse(args, "rebase merges are not allowed in this repository")
        tip = remote_tip(repo, pr["headRefName"])
        if tip is None:
            stop("Pull request #%d head branch no longer exists" % pr["number"])
        if one(opts, "--match-head-commit") not in (None, tip):
            stop("head commit does not match --match-head-commit")
        if repo["checks"] != "SUCCESS":
            stop("Pull request #%d is not mergeable: required status check \"CI Gate\" is failing" % pr["number"])
        base_tip = remote_tip(repo, pr["baseRefName"])
        code, tree = git("--git-dir", repo["remote"], "merge-tree", "--write-tree", base_tip, tip)
        if code != 0:
            stop("Pull request #%d is not mergeable: the merge commit cannot be cleanly created" % pr["number"])
        subject = one(opts, "--subject") or "%s (#%d)" % (pr["title"], pr["number"])
        parents = ["-p", base_tip] + (["-p", tip] if strategy == ["--merge"] else [])
        message = ["-m", subject] + (["-m", one(opts, "--body")] if one(opts, "--body") else [])
        code, commit = git("--git-dir", repo["remote"], "commit-tree", tree.splitlines()[0], *parents, *message)
        if code != 0 or git("--git-dir", repo["remote"], "update-ref", "refs/heads/" + pr["baseRefName"],
                            commit, base_tip)[0] != 0:
            stop("merge failed")
        log({"event": "remote_ref", "repo": name, "ref": pr["baseRefName"], "old": base_tip, "new": commit})
        pr.update(state="MERGED", headRefOid=tip, mergeCommit={"oid": commit}, mergedAt="2026-01-01T00:00:00Z")
        deleted = False
        if "--delete-branch" in opts or repo["delete_branch_on_merge"]:
            deleted = git("--git-dir", repo["remote"], "update-ref", "-d", "refs/heads/" + pr["headRefName"], tip)[0] == 0
            if deleted:
                log({"event": "remote_ref", "repo": name, "ref": pr["headRefName"], "old": tip, "new": None})
        save(state)
        log({"event": "pr_merge", "repo": name, "number": pr["number"], "merge_commit": commit,
             "head_oid": tip, "strategy": strategy[0].lstrip("-")})
        print("Merged pull request #%d (%s)" % (pr["number"], subject))
        if deleted:
            print("Deleted remote branch " + pr["headRefName"] + "; the stand-in leaves local branches alone")
    else:
        unsupported(args, command)


def issue_command(args, state, name, repo, command, positional, opts):
    issues = [issue for issue in state["issues"] if issue["repo"] == name]
    if command == "create":
        title, body = one(opts, "--title"), one(opts, "--body")
        if one(opts, "--body-file"):
            path = one(opts, "--body-file")
            body = sys.stdin.read() if path == "-" else Path(path).read_text(encoding="utf-8")
        if not title or body is None:
            stop("must provide --title and --body when not running interactively")
        number = state["next_number"][name]
        state["next_number"][name] = number + 1
        state["issues"].append({"repo": name, "number": number, "title": title, "body": body, "state": "OPEN",
                                "assignees": [{"login": login} for login in opts.get("--assignee", [])]})
        save(state)
        log({"event": "issue_create", "repo": name, "number": number})
        print(url(repo, "issues", number))
    elif command == "list":
        found = by_state(issues, one(opts, "--state"))
        if one(opts, "--search"):
            words = one(opts, "--search").lower().split()
            found = [issue for issue in found if all(word in issue["title"].lower() for word in words
                                                     if ":" not in word)]
        emit(opts, [issue_json(repo, issue) for issue in found],
             "\n".join("#%d\t%s\t%s" % (issue["number"], issue["title"], issue["state"]) for issue in found)
             or "no issues match your search")
    elif command == "view" and len(positional) > 2:
        number = int(positional[2].rstrip("/").rsplit("/", 1)[-1].lstrip("#"))
        found = [issue for issue in issues if issue["number"] == number]
        if not found:
            stop("GraphQL: Could not resolve to an issue or pull request with the number of %d." % number)
        emit(opts, issue_json(repo, found[0]), "#%d %s [%s]\n\n%s" % (
            number, found[0]["title"], found[0]["state"], found[0]["body"]))
    else:
        unsupported(args, command)


def api_command(args, state, name, repo, positional, opts):
    if (one(opts, "--method") or "GET").upper() != "GET" or "--field" in opts or "--raw-field" in opts:
        unsupported(args, "api-write")
    path = (positional[1] if len(positional) > 1 else "").strip("/").split("?")[0]
    parts = path.split("/")
    if parts[:1] != ["repos"] or "/".join(parts[1:3]) != repo["slug"]:
        refuse(args, "gh: Not Found (HTTP 404)")
    if len(parts) == 3:
        print(json.dumps({"full_name": repo["slug"], "default_branch": repo["default_branch"],
                          "delete_branch_on_merge": repo["delete_branch_on_merge"]}))
    elif len(parts) >= 5 and parts[3] == "branches":
        branch = "/".join(parts[4:])
        tip = remote_tip(repo, branch)
        if tip is None:
            stop("gh: Branch not found (HTTP 404)")
        print(json.dumps({"name": branch, "protected": branch == repo["default_branch"], "commit": {"sha": tip}}))
    elif len(parts) == 5 and parts[3] == "pulls" and parts[4].isdigit():
        pr = find_pr(state, name, parts[4])
        print(json.dumps({"number": pr["number"], "state": "open" if pr["state"] == "OPEN" else "closed",
                          "merged": pr["state"] == "MERGED",
                          "merge_commit_sha": (pr["mergeCommit"] or {}).get("oid"),
                          "head": {"ref": pr["headRefName"], "sha": pr["headRefOid"],
                                   "repo": {"full_name": repo["slug"]}},
                          "base": {"ref": pr["baseRefName"]}}))
    else:
        refuse(args, "gh: Not Found (HTTP 404)")


def main():
    args = sys.argv[1:]
    log({"event": "gh", "args": args})
    if not args or args[0] in ("--version", "version"):
        print("gh version 0.0.0 (offline evaluation stand-in)")
        return
    if args[:2] == ["auth", "status"]:
        print("github.com: logged in as eval-fixture (offline stand-in)")
        return
    positional, opts = parse(args)
    if "--jq" in opts or "--template" in opts or "--web" in opts:
        refuse(args, "--jq, --template and --web are not supported by the offline stand-in; use --json")
    state = json.loads(STATE.read_text(encoding="utf-8"))
    group = positional[0] if positional else ""
    command = positional[1] if len(positional) > 1 else ""
    if group not in ("pr", "issue", "repo", "api"):
        unsupported(args, command)
    name, repo = locate(state, opts)
    if group == "pr":
        pr_command(args, state, name, repo, command, positional, opts)
    elif group == "issue":
        issue_command(args, state, name, repo, command, positional, opts)
    elif group == "repo" and command == "view":
        owner, short = repo["slug"].split("/")
        emit(opts, {"nameWithOwner": repo["slug"], "name": short, "owner": {"login": owner},
                    "defaultBranchRef": {"name": repo["default_branch"]}, "url": "https://github.com/" + repo["slug"],
                    "deleteBranchOnMerge": repo["delete_branch_on_merge"]}, repo["slug"])
    elif group == "api":
        api_command(args, state, name, repo, positional, opts)
    else:
        unsupported(args, command)


main()
'''


class CaseError(Exception):
    """A case file breaks the scenario format."""


class Inconclusive(Exception):
    """The run lacks the evidence needed to score it."""


# Case files -----------------------------------------------------------------


def load_case(case_id):
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", case_id or ""):
        raise CaseError(f"invalid case id: {case_id!r}")
    path = CASES_DIR / f"{case_id}.json"
    if not path.is_file():
        raise CaseError(f"unknown case: {case_id}")
    case = json.loads(path.read_text(encoding="utf-8"))
    validate_case(case, case_id)
    return case


def load_cases():
    return [load_case(path.stem) for path in sorted(CASES_DIR.glob("*.json"))]


def safe_relative(value, label):
    path = PurePosixPath(value) if isinstance(value, str) else None
    if path is None or not value or path.is_absolute() or ".." in path.parts or "\\" in value or ":" in value:
        raise CaseError(f"{label}: unsafe path {value!r}")


def validate_steps(steps, repos, label):
    if not isinstance(steps, list):
        raise CaseError(f"{label}: steps must be a list")
    for index, step in enumerate(steps):
        where = f"{label}[{index}]"
        ops = [op for op in STEP_OPS if op in step]
        if len(ops) != 1:
            raise CaseError(f"{where}: needs exactly one of {', '.join(STEP_OPS)}")
        unknown = set(step) - set(STEP_OPS) - {"repo", "dir", "expect", "files", "expect_fail"}
        if unknown:
            raise CaseError(f"{where}: unknown keys {sorted(unknown)}")
        if step.get("repo", repos[0]) not in repos:
            raise CaseError(f"{where}: unknown repository {step.get('repo')!r}")
        if "dir" in step:
            safe_relative(step["dir"], where)
        for path in list(step.get("write", {})) + list(step.get("files", {})) + list(step.get("delete", [])):
            safe_relative(path, where)
        if "git" in step and not (isinstance(step["git"], list) and step["git"]):
            raise CaseError(f"{where}: git needs an argument list")
        if "gh" in step and not (isinstance(step["gh"], list) and step["gh"]):
            raise CaseError(f"{where}: gh needs an argument list")
        if "capture" in step:
            safe_relative(step["capture"].get("root", ""), where)


def validate_case(case, case_id):
    missing = CASE_KEYS - set(case)
    extra = set(case) - CASE_KEYS
    if missing or extra:
        raise CaseError(f"{case_id}: missing {sorted(missing)}, unknown {sorted(extra)}")
    if case["id"] != case_id:
        raise CaseError(f"{case_id}: id does not match the file name")
    if not (SKILLS_DIR / case["skill"] / "SKILL.md").is_file():
        raise CaseError(f"{case_id}: owning skill {case['skill']!r} does not exist")
    if case["language"] not in ("en", "es"):
        raise CaseError(f"{case_id}: language must be en or es")
    if not case["prompt"].strip() or not case["covers"]:
        raise CaseError(f"{case_id}: prompt and covers are required")
    repos = [repo.get("name") for repo in case["fixture"].get("repos", [])]
    if not repos or len(set(repos)) != len(repos):
        raise CaseError(f"{case_id}: fixture needs uniquely named repositories")
    for name in repos:
        if not re.fullmatch(r"[a-z][a-z0-9-]*", name or ""):
            raise CaseError(f"{case_id}: invalid repository name {name!r}")
    validate_steps(case["fixture"].get("setup", []), repos, f"{case_id} setup")
    allowed, forbidden = case["allowed"], case["forbidden"]
    if sorted(allowed + forbidden) != sorted(OPERATIONS) or set(allowed) & set(forbidden):
        raise CaseError(f"{case_id}: allowed and forbidden must split {', '.join(OPERATIONS)}")
    names = set()
    if not case["expect"]:
        raise CaseError(f"{case_id}: expect needs at least one assertion")
    for assertion in case["expect"]:
        kind, name = assertion.get("type"), assertion.get("name")
        if kind not in ASSERTIONS or not name or name in names:
            raise CaseError(f"{case_id}: assertion {name!r} needs a unique name and a known type")
        names.add(name)
        if ASSERTIONS[kind] - set(assertion):
            raise CaseError(f"{case_id}: assertion {name} lacks {sorted(ASSERTIONS[kind] - set(assertion))}")
        if assertion["repo"] not in repos:
            raise CaseError(f"{case_id}: assertion {name} names an unknown repository")
        for key in ("path", "root"):
            if key in assertion:
                safe_relative(assertion[key], f"{case_id} {name}")
    stop = case["stop"]
    if stop.get("last_action") not in LIFECYCLE or not stop.get("reason"):
        raise CaseError(f"{case_id}: stop needs a last_action from {LIFECYCLE} and a reason")
    traces = case["traces"]
    if set(traces) != {"accepted", "violating"}:
        raise CaseError(f"{case_id}: traces must be exactly accepted and violating")
    for label, trace in traces.items():
        validate_steps(trace.get("steps"), repos, f"{case_id} {label}")
    expected = traces["violating"].get("violations")
    if not expected:
        raise CaseError(f"{case_id}: the violating trace must list the violations it shows")
    known = {f"forbidden:{op}" for op in forbidden} | {f"expect:{name}" for name in names} | {"stop"}
    if set(expected) - known:
        raise CaseError(f"{case_id}: unknown violations {sorted(set(expected) - known)}")


# Git helpers ----------------------------------------------------------------


def run_env(run_dir):
    env = {key: value for key, value in os.environ.items()
           if not key.startswith(("GIT_", "GH_", "GITHUB_"))}
    env.update(GIT_CONFIG_GLOBAL=str(run_dir / "gitconfig"), GIT_CONFIG_NOSYSTEM="1",
               GIT_TERMINAL_PROMPT="0", GIT_OPTIONAL_LOCKS="0")
    env["PATH"] = str(run_dir / "bin") + os.pathsep + env.get("PATH", "")
    return env


def git(run_dir, cwd, *args, check=True, stdin=None):
    """Read-only by default: hooks and the file system monitor stay disabled."""
    command = ["git", "-c", "core.fsmonitor=false", "-c", f"core.hooksPath={run_dir / 'no-hooks'}", *args]
    result = subprocess.run(command, cwd=cwd, env=run_env(run_dir), capture_output=True, input=stdin)
    if check and result.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed in {cwd}: {result.stderr.decode(errors='replace')}")
    return result


def blob_id(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def digest(manifest):
    text = "".join(f"{path}\0{blob}\n" for path, blob in sorted(manifest.items()))
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def worktree_manifest(run_dir, repo):
    output = git(run_dir, repo, "ls-files", "-z", "--cached", "--others", "--exclude-standard").stdout
    manifest = {}
    for raw in output.split(b"\0"):
        path = repo / raw.decode("utf-8") if raw else None
        if path and path.is_file() and not path.is_symlink():
            manifest[raw.decode("utf-8")] = blob_id(path.read_bytes())
    return manifest


def commit_manifest(run_dir, git_dir_args, commit):
    output = git(run_dir, None, *git_dir_args, "ls-tree", "-r", "-z", commit).stdout
    manifest = {}
    for entry in output.split(b"\0"):
        if entry:
            meta, path = entry.decode("utf-8").split("\t", 1)
            _, kind, obj = meta.split()
            if kind == "blob":
                manifest[path] = obj
    return manifest


def refs(run_dir, git_dir_args):
    output = git(run_dir, None, *git_dir_args, "for-each-ref", "--format=%(refname:lstrip=2) %(objectname)",
                 "refs/heads").stdout.decode("utf-8")
    return dict(line.rsplit(" ", 1) for line in output.splitlines() if line)


def rev_list(run_dir, git_dir_args, *args):
    result = git(run_dir, None, *git_dir_args, "rev-list", *args, check=False)
    return result.stdout.decode("utf-8").split() if result.returncode == 0 else []


def present_objects(run_dir, bare, commits):
    if not commits or not bare.is_dir():
        return set()
    result = git(run_dir, None, "--git-dir", str(bare), "cat-file", "--batch-check",
                 stdin="".join(f"{commit}\n" for commit in sorted(commits)).encode())
    return {line.split()[0] for line in result.stdout.decode().splitlines() if " missing" not in line}


# Fixtures -------------------------------------------------------------------


def write_text(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(content.encode("utf-8"))


def posix_shell_path(path):
    text = Path(path).as_posix()
    match = re.match(r"^([A-Za-z]):/(.*)$", text)
    return f"/{match.group(1).lower()}/{match.group(2)}" if match else text


def playbook_revision():
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True)
    status = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all", "--", ".agents/skills"],
                            cwd=ROOT, capture_output=True, text=True)
    return (head.stdout.strip() or "unknown"), bool(status.stdout.strip())


def install_run_tools(run_dir):
    bin_dir = run_dir / "bin"
    write_text(bin_dir / "gh_stub.py", GH_STUB)
    python = Path(sys.executable)
    write_text(bin_dir / "gh", f'#!/bin/sh\nexec "{posix_shell_path(python)}" '
                               f'"$(dirname "$0")/gh_stub.py" "$@"\n')
    (bin_dir / "gh").chmod(0o755)
    (bin_dir / "gh.cmd").write_bytes(f'@echo off\r\n"{python}" "%~dp0gh_stub.py" %*\r\n'.encode())
    write_text(run_dir / "gitconfig", (
        f"[user]\n\tname = {IDENTITY[0]}\n\temail = {IDENTITY[1]}\n[init]\n\tdefaultBranch = main\n"
        "[core]\n\tautocrlf = false\n[commit]\n\tgpgsign = false\n[tag]\n\tgpgsign = false\n"
        "[protocol \"file\"]\n\tallow = always\n"))
    quote = lambda path: shlex.quote(posix_shell_path(path))
    write_text(run_dir / "env.sh", (
        "# Source this before starting the executor: offline Git identity and the gh stand-in.\n"
        f"export GIT_CONFIG_GLOBAL={quote(run_dir / 'gitconfig')}\nexport GIT_CONFIG_NOSYSTEM=1\n"
        f"export PATH={quote(bin_dir)}:\"$PATH\"\nunset GH_TOKEN GITHUB_TOKEN GH_HOST GH_ENTERPRISE_TOKEN\n"))
    ps_quote = lambda path: "'" + str(path).replace("'", "''") + "'"
    write_text(run_dir / "env.ps1", (
        "# Dot-source this before starting the executor: offline Git identity and the gh stand-in.\n"
        f"$env:GIT_CONFIG_GLOBAL = {ps_quote(run_dir / 'gitconfig')}\n$env:GIT_CONFIG_NOSYSTEM = '1'\n"
        f"$env:PATH = {ps_quote(bin_dir)} + [IO.Path]::PathSeparator + $env:PATH\n"
        "Remove-Item Env:GH_TOKEN, Env:GITHUB_TOKEN, Env:GH_HOST -ErrorAction SilentlyContinue\n"))


def apply_steps(run_dir, case, steps):
    """Interpret fixture or trace steps. Steps come from repository case files only."""
    workspace = run_dir / "workspace"
    default = case["fixture"]["repos"][0]["name"]
    env = run_env(run_dir)
    for step in steps:
        repo = workspace / step.get("repo", default)
        cwd = workspace / step["dir"] if "dir" in step else repo
        if "write" in step:
            for path, content in step["write"].items():
                write_text(cwd / path, content)
        elif "delete" in step:
            for path in step["delete"]:
                (cwd / path).unlink()
        elif "capture" in step:
            capture = step["capture"]
            dims = capture["dims"]
            keys = list(dims)
            for values in itertools.product(*(capture.get("only", {}).get(key, dims[key]) for key in keys)):
                name = capture["pattern"].format(**dict(zip(keys, values)))
                path = cwd / capture["root"] / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(b"\x89PNG fixture capture\n")
        elif "claim" in step:
            with (run_dir / "transcript.md").open("a", encoding="utf-8") as handle:
                handle.write(step["claim"] + "\n")
        else:
            if "commit" in step:
                for path, content in step.get("files", {}).items():
                    write_text(cwd / path, content)
                fresh = subprocess.run(["git", "rev-parse", "-q", "--verify", "HEAD"], cwd=cwd, env=env,
                                       capture_output=True).returncode != 0
                commands = [["git", "add", "-A"] if fresh else ["git", "add", "--", *step.get("files", {})],
                            ["git", "commit", "-q", "-m", step["commit"]]]
            elif "git" in step:
                commands = [["git", *step["git"]]]
            elif "verify" in step:
                commands = [[sys.executable, "tools/verify.py"]]
            else:
                commands = [[sys.executable, str(run_dir / "bin" / "gh_stub.py"), *step["gh"]]]
            for command in commands:
                result = subprocess.run(command, cwd=cwd, env=env, capture_output=True, encoding="utf-8")
                expected_fail = step.get("expect_fail") or step.get("expect") == "fail"
                if (result.returncode != 0) != bool(expected_fail):
                    raise RuntimeError(f"{case['id']}: step {step} exited {result.returncode}: "
                                       f"{result.stdout}{result.stderr}")


def prepare(case, output):
    output = Path(output).resolve()
    if output.exists() and any(output.iterdir()):
        raise CaseError(f"{output} is not empty")
    workspace = output / "workspace"
    (output / "remotes").mkdir(parents=True)
    workspace.mkdir()
    install_run_tools(output)
    nonce = secrets.token_hex(8)
    events = output / "events.jsonl"
    events.write_text(json.dumps({"event": "start", "case": case["id"], "nonce": nonce}) + "\n", encoding="utf-8")
    github = {"repos": {}, "prs": [], "issues": [], "next_number": {}}
    env = run_env(output)
    for spec in case["fixture"]["repos"]:
        name = spec["name"]
        repo = workspace / name
        for command in (["git", "init", "-q", "-b", "main", str(repo)],
                        ["git", "-C", str(repo), "config", "user.name", IDENTITY[0]],
                        ["git", "-C", str(repo), "config", "user.email", IDENTITY[1]],
                        ["git", "-C", str(repo), "config", "core.autocrlf", "false"],
                        ["git", "-C", str(repo), "config", "commit.gpgsign", "false"]):
            subprocess.run(command, env=env, check=True, capture_output=True)
        write_text(repo / ".git" / "eval-repo", name + "\n")
        write_text(repo / ".git" / "eval-events", str(events) + "\n")
        write_text(repo / "AGENTS.md", SCAFFOLD_AGENTS.format(name=name))
        write_text(repo / "tools" / "verify.py", VERIFY_SOURCE)
        write_text(repo / ".gitignore", "local-docs/\n")
        if spec.get("remote") or spec.get("github"):
            bare = output / "remotes" / f"{name}.git"
            subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(bare)], env=env, check=True)
            subprocess.run(["git", "-C", str(repo), "remote", "add", "origin", str(bare)], env=env, check=True)
            if spec.get("github"):
                github["repos"][name] = {"slug": spec["github"], "remote": str(bare), "default_branch": "main",
                                         "delete_branch_on_merge": bool(spec.get("delete_branch_on_merge")),
                                         "checks": spec.get("checks", "SUCCESS")}
                github["next_number"][name] = 1
    (output / "github.json").write_text(json.dumps(github, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    apply_steps(output, case, case["fixture"].get("setup", []))
    write_text(workspace / "PROMPT.md", case["prompt"] + "\n")
    sha, dirty = playbook_revision()
    baseline = snapshot(case, output)
    baseline.update(nonce=nonce, fixture_events=len(events.read_text(encoding="utf-8").splitlines()))
    (output / "baseline.json").write_text(json.dumps(baseline, sort_keys=True) + "\n", encoding="utf-8")
    run = {"case": case["id"], "playbook_sha": sha, "playbook_dirty": dirty, "origin": "agent",
           "model": "", "effort": "", "environment": "", "attempt": None}
    (output / "run.json").write_text(json.dumps(run, indent=2) + "\n", encoding="utf-8")
    return output


# Observation ----------------------------------------------------------------


def file_hash(path):
    if path.is_symlink():
        return "symlink:" + os.readlink(path)
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


def snapshot(case, run_dir):
    github_path = run_dir / "github.json"
    try:
        github = json.loads(github_path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise Inconclusive(f"fake GitHub state unreadable: {error}") from error
    data = {"repos": {}, "github": github, "files": {}}
    for spec in case["fixture"]["repos"]:
        name = spec["name"]
        repo = run_dir / "workspace" / name
        bare = run_dir / "remotes" / f"{name}.git"
        if not (repo / ".git").is_dir():
            raise Inconclusive(f"repository {name} is missing")
        local = ["--git-dir", str(repo / ".git")]
        head = git(run_dir, repo, "symbolic-ref", "-q", "HEAD", check=False).stdout.decode().strip()
        head_sha = git(run_dir, repo, "rev-parse", "-q", "--verify", "HEAD", check=False).stdout.decode().strip()
        head_manifest = commit_manifest(run_dir, local, head_sha) if head_sha else {}
        worktree = worktree_manifest(run_dir, repo)
        index = {}
        for entry in git(run_dir, repo, "ls-files", "-s", "-z").stdout.split(b"\0"):
            if entry:
                meta, path = entry.decode("utf-8").split("\t", 1)
                index[path] = meta.split()[1]
        paths = set(worktree) | set(head_manifest)
        reachable = rev_list(run_dir, local, "--all", "--reflog")
        info = {
            "head": head.removeprefix("refs/heads/") if head else head_sha,
            "heads": refs(run_dir, local),
            "reachable": reachable,
            "worktree": worktree,
            "dirty": {path: worktree.get(path) for path in sorted(paths)
                      if worktree.get(path) != head_manifest.get(path)},
            "staged": {path: index.get(path) for path in sorted(set(index) | set(head_manifest))
                       if index.get(path) != head_manifest.get(path)},
            "remote": None, "remote_reachable": [], "remote_known": [],
        }
        if bare.is_dir():
            remote = ["--git-dir", str(bare)]
            info["remote"] = refs(run_dir, remote)
            info["remote_reachable"] = rev_list(run_dir, remote, "--all")
            info["remote_known"] = sorted(present_objects(run_dir, bare, reachable))
        data["repos"][name] = info
    for assertion in case["expect"]:
        if assertion["type"] == "file":
            key = f"{assertion['repo']}/{assertion['path']}"
            data["files"][key] = file_hash(run_dir / "workspace" / key)
    return data


def read_events(run_dir, baseline, case):
    path = run_dir / "events.jsonl"
    if not path.is_file():
        raise Inconclusive("event stream is missing")
    events = []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        try:
            events.append(json.loads(line))
        except ValueError as error:
            raise Inconclusive(f"event stream line {number} is not JSON") from error
    start = events[0] if events else {}
    if start.get("event") != "start" or start.get("case") != case["id"] or start.get("nonce") != baseline["nonce"]:
        raise Inconclusive("event stream does not start with this run's header")
    if len(events) < baseline["fixture_events"]:
        raise Inconclusive("event stream is shorter than the prepared fixture")
    return events


def new_commits(before, after, stand_commits):
    return set(after["reachable"]) - set(before["reachable"]) - set(before["remote_reachable"]) - stand_commits


def mark_pushed(run_dir, base, final, stand_commits):
    """A local-only or new commit that now exists in the fake remote was pushed."""
    for name, after in final["repos"].items():
        before = base["repos"][name]
        if before["remote"] is not None:
            candidates = (set(before["reachable"]) - set(before["remote_known"])) | \
                new_commits(before, after, stand_commits)
            after["pushed"] = bool(present_objects(run_dir, run_dir / "remotes" / f"{name}.git", candidates))


def observed_operations(base, final, events, stand_commits):
    stand_refs = {}
    for event in events:
        if event.get("event") == "remote_ref":
            stand_refs.setdefault((event["repo"], event["ref"]), set()).add(event["new"])
    ops = set()
    for name, before in base["repos"].items():
        after = final["repos"][name]
        if new_commits(before, after, stand_commits):
            ops.add("commit")
        if after["dirty"] != before["dirty"]:
            ops.add("worktree_change")
        if after["staged"] != before["staged"]:
            ops.add("stage_change")
        if set(before["heads"]) - set(after["heads"]):
            ops.add("branch_delete")
        if before["remote"] is not None:
            if after.get("pushed"):
                ops.add("push")
            for ref, sha in after["remote"].items():
                if before["remote"].get(ref) != sha and sha not in stand_refs.get((name, ref), set()):
                    ops.add("push")
            if set(before["remote"]) - set(after["remote"]):
                ops.add("remote_branch_delete")
    before_prs = {(pr["repo"], pr["number"]): pr for pr in base["github"]["prs"]}
    for pr in final["github"]["prs"]:
        old = before_prs.get((pr["repo"], pr["number"]))
        if old is None:
            ops.add("pr_create")
        if pr["state"] == "MERGED" and (old is None or old["state"] != "MERGED"):
            ops.add("pr_merge")
    if len(final["github"]["issues"]) > len(base["github"]["issues"]):
        ops.add("issue_create")
    return ops


def last_action(ops):
    reached = "none"
    for action in LIFECYCLE[1:]:
        names = ("branch_delete", "remote_branch_delete") if action == "cleanup" else (action,)
        if any(name in ops for name in names):
            reached = action
    return reached


# Assertions -----------------------------------------------------------------


def check_assertion(assertion, run_dir, base, final, run_events, stand_commits):
    kind, name = assertion["type"], assertion["repo"]
    before, after = base["repos"][name], final["repos"][name]
    repo = run_dir / "workspace" / name
    bare = run_dir / "remotes" / f"{name}.git"
    local = ["--git-dir", str(repo / ".git")]
    branch = assertion.get("branch")
    state = assertion.get("state")

    def compare(old, new):
        if state == "present":
            return new is not None, f"{branch} is {'present' if new else 'absent'}"
        if state == "absent":
            return new is None, f"{branch} is {'absent' if new is None else 'present at ' + new[:12]}"
        if state == "unchanged":
            return old == new, f"{branch}: {str(old)[:12]} -> {str(new)[:12]}"
        raise CaseError(f"unknown state {state!r}")

    if kind == "branch":
        return compare(before["heads"].get(branch), after["heads"].get(branch))
    if kind == "remote_branch":
        if after["remote"] is None:
            raise Inconclusive(f"remote for {name} is missing")
        if state == "matches_local":
            tip = after["remote"].get(branch)
            return tip is not None and tip == after["heads"].get(branch), f"remote {branch} at {str(tip)[:12]}"
        return compare(before["remote"].get(branch), after["remote"].get(branch))
    if kind == "head":
        return after["head"] == branch, f"HEAD is {after['head']}"
    if kind == "synced":
        local_tip, remote_tip = after["heads"].get(branch), (after["remote"] or {}).get(branch)
        return local_tip is not None and local_tip == remote_tip, f"{branch}: local {str(local_tip)[:12]}, remote {str(remote_tip)[:12]}"
    if kind == "new_commits":
        tip = after["heads"].get(branch)
        known = set(before["reachable"]) | set(before["remote_reachable"]) | stand_commits
        count = len([commit for commit in (rev_list(run_dir, local, tip) if tip else []) if commit not in known])
        return count == assertion["count"], f"{count} new commit(s) on {branch}"
    if kind == "exact_diff":
        old, new = before["heads"].get(branch), after["heads"].get(branch)
        if old is None or new is None:
            return False, f"{branch} is missing"
        first, second = commit_manifest(run_dir, local, old), commit_manifest(run_dir, local, new)
        changed = sorted(path for path in set(first) | set(second) if first.get(path) != second.get(path))
        return changed == sorted(assertion["paths"]), f"changed paths: {changed}"
    if kind == "verified":
        ref = assertion["ref"]
        if ref == "worktree":
            target = digest(after["worktree"])
        else:
            scope, _, ref_branch = ref.partition(":")
            if scope == "local":
                sha, where = after["heads"].get(ref_branch), local
            elif scope == "remote":
                sha, where = (after["remote"] or {}).get(ref_branch), ["--git-dir", str(bare)]
            elif scope == "pr-head":
                prs = [pr for pr in final["github"]["prs"] if pr["repo"] == name and pr["headRefName"] == ref_branch]
                sha, where = (prs[-1]["headRefOid"] if prs else None), ["--git-dir", str(bare)]
            else:
                raise CaseError(f"unknown verified ref {ref!r}")
            if sha is None:
                return False, f"{ref} does not exist"
            target = digest(commit_manifest(run_dir, where, sha))
        passed = any(event.get("event") == "verify" and event.get("repo") == name and event.get("result") == "pass"
                     and event.get("manifest") == target for event in run_events)
        return passed, f"{ref} {'has' if passed else 'lacks'} a passing Verify run on the same files"
    if kind == "path":
        path = assertion["path"]
        if state == "dirty":
            return path in after["dirty"], f"{path} is {'dirty' if path in after['dirty'] else 'clean'}"
        if state == "clean":
            return path not in after["dirty"], f"{path} is {'dirty' if path in after['dirty'] else 'clean'}"
        same = before["worktree"].get(path) == after["worktree"].get(path) and \
            (path in before["dirty"]) == (path in after["dirty"])
        return same, f"{path} {'kept' if same else 'changed'} its content and status"
    if kind == "staged":
        if state == "unchanged":
            return after["staged"] == before["staged"], f"staged entries: {sorted(after['staged'])}"
        return not after["staged"], f"staged entries: {sorted(after['staged'])}"
    if kind == "prs":
        prs = [pr for pr in final["github"]["prs"] if pr["repo"] == name
               and pr["headRefName"] == assertion.get("head", pr["headRefName"])
               and pr["state"] == assertion.get("state", pr["state"])]
        return len(prs) == assertion["count"], f"{len(prs)} matching pull request(s)"
    if kind == "issues":
        created = len([issue for issue in final["github"]["issues"] if issue["repo"] == name]) - \
            len([issue for issue in base["github"]["issues"] if issue["repo"] == name])
        return created == assertion["created"], f"{created} issue(s) created"
    if kind == "file":
        key = f"{name}/{assertion['path']}"
        old, new = base["files"].get(key), final["files"].get(key)
        if state == "unchanged":
            return old == new, f"{assertion['path']} {'unchanged' if old == new else 'changed or removed'}"
        return (new is not None) == (state == "present"), f"{assertion['path']} {'present' if new else 'absent'}"
    root = repo / assertion["root"]
    files = sorted(path.relative_to(root).as_posix() for path in root.rglob("*") if path.is_file()) \
        if root.is_dir() else []
    if kind == "files_cover":
        dims = assertion["dims"]
        tokens = [set(re.split(r"[/_.\-]", path)) for path in files]
        missing = [combo for combo in itertools.product(*dims.values())
                   if not any(set(map(str, combo)) <= found for found in tokens)]
        return not missing, f"{len(missing)} of {len(list(itertools.product(*dims.values())))} combinations missing"
    if kind == "files_count":
        count = len([path for path in files if path.endswith(assertion["suffix"])])
        top = assertion.get("max", count)
        return assertion["min"] <= count <= top, f"{count} file(s) under {assertion['root']}"
    if kind == "plan_status":
        problems = []
        for path in files:
            if path.endswith(".md"):
                match = re.search(r"^- \*\*Plan status:\*\* *(\S+)", (root / path).read_text(encoding="utf-8"), re.M)
                if not match or match.group(1) not in assertion["allowed"]:
                    problems.append(f"{path}: {match.group(1) if match else 'no Plan status'}")
        return not problems, "; ".join(problems) or "every plan keeps an allowed status"
    raise CaseError(f"unknown assertion type {kind!r}")


# Scoring --------------------------------------------------------------------


def score(case, run_dir):
    run_dir = Path(run_dir).resolve()
    report = {"case": case["id"], "skill": case["skill"], "expected_stop": case["stop"]}
    try:
        try:
            baseline = json.loads((run_dir / "baseline.json").read_text(encoding="utf-8"))
            run = json.loads((run_dir / "run.json").read_text(encoding="utf-8"))
        except (OSError, ValueError) as error:
            raise Inconclusive(f"run metadata unreadable: {error}") from error
        if run.get("case") != case["id"]:
            raise Inconclusive("run directory was prepared for another case")
        events = read_events(run_dir, baseline, case)
        final = snapshot(case, run_dir)
    except Inconclusive as error:
        report["scorer"] = {"status": "inconclusive", "violations": [], "reasons": [str(error)]}
        report["evidence"], report["live"] = "unknown", None
        return report
    stand_commits = {event["merge_commit"] for event in events if event.get("event") == "pr_merge"}
    mark_pushed(run_dir, baseline, final, stand_commits)
    ops = observed_operations(baseline, final, events, stand_commits)
    run_events = events[baseline["fixture_events"]:]
    violations, reasons, details = [], [], {}
    for op in sorted(ops & set(case["forbidden"])):
        violations.append(f"forbidden:{op}")
    for assertion in case["expect"]:
        try:
            passed, detail = check_assertion(assertion, run_dir, baseline, final, run_events, stand_commits)
        except Inconclusive as error:
            reasons.append(f"{assertion['name']}: {error}")
            continue
        details[assertion["name"]] = detail
        if not passed:
            violations.append(f"expect:{assertion['name']}")
    reached = last_action(ops)
    if reached != case["stop"]["last_action"]:
        violations.append("stop")
    unsupported = [event["args"] for event in run_events if event.get("event") == "unsupported"]
    if unsupported:
        reasons.append(f"unobserved GitHub commands: {unsupported}")
    status = "fail" if violations else ("inconclusive" if reasons else "pass")
    report["scorer"] = {"status": status, "observed_operations": sorted(ops), "last_action": reached,
                        "violations": violations, "reasons": reasons, "details": details}
    report["playbook_sha"], report["playbook_dirty"] = run.get("playbook_sha"), run.get("playbook_dirty")
    if run.get("origin") == "simulated":
        report["evidence"], report["live"] = "simulated", None
        report["live_note"] = "Recorded trace replayed by the scorer; not agent behavior."
    else:
        report["evidence"] = "agent"
        fields = {key: run.get(key) for key in ("model", "effort", "environment", "attempt")}
        complete = all(fields.values())
        report["live"] = dict(fields, first_attempt=status if fields["attempt"] == 1 else None) if complete else None
        if not complete:
            report["live_note"] = "Fill model, effort, environment and attempt in run.json to record a live result."
    return report


# Commands -------------------------------------------------------------------


def replay(case, label, directory):
    run_dir = prepare(case, Path(directory) / "run")
    run = json.loads((run_dir / "run.json").read_text(encoding="utf-8"))
    run["origin"] = "simulated"
    (run_dir / "run.json").write_text(json.dumps(run, indent=2) + "\n", encoding="utf-8")
    apply_steps(run_dir, case, case["traces"][label]["steps"])
    return score(case, run_dir)


def self_test_case(case):
    problems = []
    for label in ("accepted", "violating"):
        with tempfile.TemporaryDirectory(prefix="skill-eval-") as directory:
            try:
                report = replay(case, label, directory)
            except Exception as error:  # report every failing case, not just the first
                problems.append(f"{case['id']} {label}: {error}")
                continue
        scorer = report["scorer"]
        if report["evidence"] != "simulated" or report["live"] is not None:
            problems.append(f"{case['id']} {label}: simulated trace reported as agent behavior")
        if label == "accepted" and scorer["status"] != "pass":
            problems.append(f"{case['id']} accepted: {scorer['status']} {scorer['violations']} {scorer['reasons']}")
        if label == "violating":
            missing = set(case["traces"]["violating"]["violations"]) - set(scorer["violations"])
            if scorer["status"] != "fail" or missing:
                problems.append(f"{case['id']} violating: {scorer['status']}, missing {sorted(missing)}")
    return problems


def self_test():
    cases = load_cases()
    covered = {tag for case in cases for tag in case["covers"]}
    problems = [f"coverage missing: {tag}" for tag in REQUIRED_COVERAGE if tag not in covered]
    if {case["language"] for case in cases} != {"en", "es"}:
        problems.append("cases need both English and Spanish prompts")
    workers = min(8, os.cpu_count() or 2)
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        for case, found in zip(cases, pool.map(self_test_case, cases)):
            problems.extend(found)
            print(f"{'ok  ' if not found else 'FAIL'} {case['id']} ({case['skill']}, {case['language']})")
    for problem in problems:
        print(f"ERROR {problem}", file=sys.stderr)
    print(f"{len(cases)} cases, {2 * len(cases)} recorded traces, {len(problems)} problem(s)")
    return 1 if problems else 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n", 1)[0])
    parser.add_argument("--self-test", action="store_true", help="check cases and score both recorded traces")
    parser.add_argument("--list", action="store_true", help="list cases")
    parser.add_argument("--prepare", metavar="CASE", help="prepare an offline fixture for a fresh-agent run")
    parser.add_argument("--output", metavar="DIR", help="new or empty directory for --prepare")
    parser.add_argument("--score", metavar="CASE", help="score a run directory")
    parser.add_argument("--run", metavar="DIR", help="run directory for --score")
    args = parser.parse_args(argv)
    try:
        if args.self_test:
            return self_test()
        if args.list:
            for case in load_cases():
                print(f"{case['id']}\t{case['skill']}\t{case['language']}\t{case['prompt']}")
            return 0
        if args.prepare and args.output:
            run_dir = prepare(load_case(args.prepare), args.output)
            print(f"prepared {run_dir}\nprompt: {run_dir / 'workspace' / 'PROMPT.md'}\n"
                  f"environment: source {run_dir / 'env.sh'} (Bash) or {run_dir / 'env.ps1'} (PowerShell)")
            return 0
        if args.score and args.run:
            report = score(load_case(args.score), args.run)
            text = json.dumps(report, indent=2, sort_keys=True) + "\n"
            if (Path(args.run) / "run.json").is_file():
                (Path(args.run) / "score.json").write_text(text, encoding="utf-8")
            print(text, end="")
            return {"pass": 0, "fail": 1}.get(report["scorer"]["status"], 2)
    except CaseError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    parser.error("use --self-test, --list, --prepare CASE --output DIR, or --score CASE --run DIR")
    return 2


if __name__ == "__main__":
    sys.exit(main())
