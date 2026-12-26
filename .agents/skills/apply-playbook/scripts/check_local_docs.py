"""Check local-docs: execution plans, issue drafts, disposable tmp, private keep.

Exit codes: 0 = no findings, 1 = findings remain, 2 = precondition failed.
Only these may be deleted, and only with --fix: a done plan whose every delivery
has a recorded PR identity (owner/repo#number@head-sha -> base) that GitHub
confirms merged; an issue draft whose receipt matches the posted issue; and tmp
entries older than seven days. Missing proof preserves the file. Human-owned keep
is never inspected. --plan-path is a read-only preflight and cannot be combined
with --fix. --draft-digest PATH prints the body digest an issue receipt records.
"""

import argparse
import hashlib
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import time
from pathlib import Path, PurePosixPath


def linked(path):
    return path.is_symlink() or getattr(path, "is_junction", lambda: False)()


def run(root, args):
    executable = shutil.which(args[0])
    if executable is None:
        raise FileNotFoundError(f"{args[0]} is not available on PATH")
    # Decode here, not in subprocess: invalid UTF-8 must raise ValueError on every platform.
    return subprocess.run([executable, *args[1:]], cwd=root, capture_output=True,
                          check=True).stdout.decode("utf-8")


def retry_writable(function, path, _error):
    """Clear the Windows read-only attribute once; never through a link."""
    if os.name != "nt" or function not in (os.unlink, os.rmdir) or linked(Path(path)):
        raise
    os.chmod(path, stat.S_IWRITE)
    function(path)


def remove(path):
    if path.is_dir():
        handler = "onexc" if sys.version_info >= (3, 12) else "onerror"
        shutil.rmtree(path, **{handler: retry_writable})
        return
    try:
        os.unlink(path)
    except PermissionError as error:
        retry_writable(os.unlink, path, error)


IDENTITY = (r"(?P<repo>[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)#(?P<number>[1-9][0-9]*)"
            r"@(?P<sha>[0-9a-f]{40}) -> (?P<base>[^\s`|]+)")
NOTE_IDENTITY = re.compile(r"Delivery (?P<delivery>[0-9]+) = `?" + IDENTITY + "`?")
RECEIPT = re.compile(r"<!-- issue: (?P<repo>[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)#(?P<number>[1-9][0-9]*) "
                     r"sha256=(?P<digest>[0-9a-f]{64}) tracker=(?P<tracker>done|pending|none) -->")


def sections(text, title):
    return re.findall(rf"^## {re.escape(title)}[ \t]*\n(.*?)(?=^## |\Z)", text, re.M | re.S)


def table_cells(line):
    if not line.endswith("|") or len(line) < 2:
        return None
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", line[1:-1])]


def parse_deliveries(text):
    """Return (rows, problem). Any doubt about the table is a problem, never a partial result."""
    found = sections(text, "Deliveries")
    if not found:
        return [], None
    if len(found) > 1:
        return [], "more than one Deliveries section"
    tables, current = [], None
    for line in found[0].splitlines():
        if line.strip().startswith("|"):
            if current is None:
                current = []
                tables.append(current)
            current.append(line.strip())
        else:
            current = None
    if not tables:
        return [], None
    if len(tables) > 1:
        return [], "more than one Deliveries table"
    header = table_cells(tables[0][0])
    if header is None or header.count("Delivery") != 1 or header.count("Branch") != 1:
        return [], "Deliveries table needs exactly one Delivery and one Branch column"
    if header.count("PR identity") > 1:
        return [], "Deliveries table has more than one PR identity column"
    separator = table_cells(tables[0][1]) if len(tables[0]) > 1 else None
    if separator is None or len(separator) != len(header) or not all(
            re.fullmatch(r":?-{3,}:?", cell) for cell in separator):
        return [], "Deliveries table has no valid separator row"
    delivery_column, branch_column = header.index("Delivery"), header.index("Branch")
    identity_column = header.index("PR identity") if "PR identity" in header else None
    rows, deliveries, branches = [], set(), set()
    for number, line in enumerate(tables[0][2:], 1):
        cells = table_cells(line)
        if cells is None or len(cells) != len(header):
            return [], f"Deliveries row {number} does not have {len(header)} cells"
        delivery = cells[delivery_column]
        branch = re.fullmatch(r"`([^`\s]+)`|([^`\s]+)", cells[branch_column])
        if not re.fullmatch(r"[0-9]+", delivery) or delivery in deliveries:
            return [], f"Deliveries row {number} has a missing or repeated delivery ID"
        if branch is None:
            return [], f"Deliveries row {number} has a missing or invalid branch"
        branch = branch.group(1) or branch.group(2)
        if branch in branches:
            return [], f"Deliveries row {number} repeats branch {branch}"
        identities = set()
        if identity_column is not None and cells[identity_column]:
            identity = re.fullmatch(IDENTITY, cells[identity_column].strip("`").strip())
            if identity is None:
                return [], f"Deliveries row {number} has an invalid PR identity"
            identities.add(identity.groups())
        deliveries.add(delivery)
        branches.add(branch)
        rows.append({"delivery": delivery, "branch": branch, "identities": identities})
    for progress in sections(text, "Progress"):
        for note in NOTE_IDENTITY.finditer(progress):
            row = next((row for row in rows if row["delivery"] == note.group("delivery")), None)
            if row is None:
                return [], f"Progress notes name unknown delivery {note.group('delivery')}"
            row["identities"].add(note.group("repo", "number", "sha", "base"))
    for row in rows:
        if len(row["identities"]) > 1:
            return [], f"delivery {row['delivery']} has an ambiguous PR identity"
    return rows, None


def draft_parts(text):
    """Split an issue draft into (title, receipt line or None, body)."""
    lines = text.replace("\r\n", "\n").split("\n")
    title = re.fullmatch(r"<!-- title: (.+) -->", lines[0]) if lines else None
    if title is None:
        return None, None, None
    receipt = lines[1] if len(lines) > 1 and lines[1].startswith("<!-- issue:") else None
    body = "\n".join(lines[2 if receipt is not None else 1:])
    return title.group(1), receipt, body


def body_digest(body):
    return hashlib.sha256(body.replace("\r\n", "\n").strip("\n").encode("utf-8")).hexdigest()


class Check:
    def __init__(self, root, fix):
        self.root = root
        self.fix = fix
        self.counts = {"DELETE": 0, "FINDING": 0, "UNVERIFIED": 0}
        self.remaining = 0
        self.cutoff = time.time() - 7 * 24 * 60 * 60

    def report(self, kind, path, reason):
        self.counts[kind] += 1
        print(f"{kind} {path.relative_to(self.root).as_posix()}: {reason}")
        if kind != "DELETE" or not self.fix:
            self.remaining += 1

    def delete(self, path, reason):
        if self.fix:
            if linked(path):
                self.report("FINDING", path, "linked entries are never deleted")
                return
            try:
                remove(path)
            except OSError as error:
                self.report("FINDING", path, f"could not delete: {error}")
                return
        self.report("DELETE", path, reason)

    def github(self, path, args):
        try:
            result = json.loads(run(self.root, ["gh", *args]))
            if not isinstance(result, dict):
                raise ValueError("expected a JSON object")
            return result
        except (OSError, subprocess.CalledProcessError, ValueError):
            self.report("UNVERIFIED", path, "GitHub CLI unavailable or query failed")
            return None

    def valid_branch(self, branch):
        git = shutil.which("git")
        if git is None:
            raise FileNotFoundError("git is not available on PATH")
        return subprocess.run([git, "check-ref-format", "--branch", branch], cwd=self.root,
                              capture_output=True).returncode == 0

    def plan(self, path):
        text = path.read_text(encoding="utf-8")
        status = re.search(r"^- \*\*Plan status:\*\* (.*?)\s*$", text, re.M)
        status = status.group(1) if status else None
        valid = status in {"draft", "ready", "in progress", "done"}
        if not valid:
            self.report("FINDING", path, f"invalid Plan status: {status!r}")
        rows, problem = parse_deliveries(text)
        invalid = next((row["branch"] for row in rows if not self.valid_branch(row["branch"])), None)
        if problem is None and invalid is not None:
            problem = f"invalid branch name: {invalid}"
        if problem is not None:
            self.report("UNVERIFIED", path, f"{problem}; kept for manual review")
            return
        if not rows:
            self.report("FINDING", path, "no Deliveries branch")
        if status != "done" or not rows:
            return
        missing = [row["delivery"] for row in rows if not row["identities"]]
        if missing:
            self.report("UNVERIFIED", path,
                        f"no recorded PR identity for delivery {', '.join(missing)}; kept for manual review")
            return
        for row in rows:
            repo, number, sha, base = next(iter(row["identities"]))
            pr = self.github(path, ["pr", "view", number, "--repo", repo, "--json",
                                    "number,state,url,headRefName,headRefOid,baseRefName"])
            if pr is None:
                return
            label = f"delivery {row['delivery']} PR {repo}#{number}"
            mismatch = None
            if pr.get("number") != int(number) or not str(pr.get("url", "")).lower().endswith(
                    f"/{repo}/pull/{number}".lower()):
                mismatch = f"{label} is not the recorded PR"
            elif pr.get("state") != "MERGED":
                mismatch = f"{label} is {pr.get('state')}, not MERGED"
            elif pr.get("headRefName") != row["branch"]:
                mismatch = f"{label} head branch is {pr.get('headRefName')!r}, not {row['branch']!r}"
            elif pr.get("headRefOid") != sha:
                mismatch = f"{label} head is {pr.get('headRefOid')}, not the recorded {sha}"
            elif pr.get("baseRefName") != base:
                mismatch = f"{label} base is {pr.get('baseRefName')!r}, not {base!r}"
            if mismatch:
                self.report("UNVERIFIED", path, f"{mismatch}; kept for manual review")
                return
        self.delete(path, "every delivery's recorded PR is merged with the recorded head and base")

    def issue(self, path):
        title, receipt_line, body = draft_parts(path.read_text(encoding="utf-8"))
        if title is None or receipt_line is None:
            # Unposted, or posted without a receipt: only a human can tell; keep it.
            return
        receipt = RECEIPT.fullmatch(receipt_line)
        if receipt is None:
            self.report("UNVERIFIED", path, "malformed issue receipt; kept for manual review")
            return
        repo, number = receipt.group("repo"), receipt.group("number")
        if receipt.group("digest") != body_digest(body):
            self.report("UNVERIFIED", path, f"local draft changed after posting {repo}#{number}; kept")
            return
        if receipt.group("tracker") == "pending":
            self.report("UNVERIFIED", path,
                        f"tracker handoff pending; retry against {repo}#{number} instead of creating an issue")
            return
        issue = self.github(path, ["issue", "view", number, "--repo", repo, "--json",
                                   "number,url,title,body,projectItems"])
        if issue is None:
            return
        mismatch = None
        if issue.get("number") != int(number) or not str(issue.get("url", "")).lower().endswith(
                f"/{repo}/issues/{number}".lower()):
            mismatch = "is not the recorded issue"
        elif issue.get("title") != title:
            mismatch = "title differs from the draft"
        elif body_digest(str(issue.get("body") or "")) != body_digest(body):
            mismatch = "body differs from the draft"
        elif receipt.group("tracker") == "done" and not issue.get("projectItems"):
            mismatch = "tracker readback found no project item"
        if mismatch:
            self.report("UNVERIFIED", path, f"{repo}#{number} {mismatch}; kept for manual review")
            return
        self.delete(path, f"{repo}#{number} matches the draft title and body")

    def documents(self, bucket, handler):
        for path in sorted(bucket.iterdir()):
            if linked(path):
                self.report("FINDING", path, "linked entries are never followed")
            elif not path.is_file() or path.suffix != ".md":
                self.report("FINDING", path, "only Markdown files belong in this bucket")
            else:
                handler(path)

    def newest_mtime(self, path):
        if linked(path):
            self.report("FINDING", path, "linked entries are never followed")
            return None
        newest = path.stat().st_mtime
        if path.is_dir():
            for child in path.iterdir():
                modified = self.newest_mtime(child)
                if modified is None:
                    return None
                newest = max(newest, modified)
        return newest

    def inspect(self, local):
        for path in sorted(local.iterdir()):
            # Do not even stat or list human-owned material.
            if path.name == "keep":
                continue
            if linked(path):
                self.report("FINDING", path, "linked entries are never followed")
            elif path.name == "README.md" and path.is_file():
                continue
            elif path.name in {"execution", "issues", "tmp"} and path.is_dir():
                if path.name == "execution":
                    self.documents(path, self.plan)
                elif path.name == "issues":
                    self.documents(path, self.issue)
                else:
                    for entry in sorted(path.iterdir()):
                        newest = self.newest_mtime(entry)
                        if newest is not None and newest < self.cutoff:
                            self.delete(entry, "newest modification is older than seven days")
            else:
                self.report("FINDING", path, "unexpected local-docs root entry")


def validate_plan_path(raw):
    normalized = raw.replace("\\", "/")
    rel = PurePosixPath(normalized)
    if rel.is_absolute() or len(rel.parts) != 3:
        raise ValueError("plan-path must be a project-relative Markdown file directly inside local-docs/execution/")
    if rel.parts[:2] != ("local-docs", "execution") or rel.parts[2] in {"", ".", ".."}:
        raise ValueError("plan-path must be a project-relative Markdown file directly inside local-docs/execution/")
    if rel.suffix != ".md" or rel.name == ".md":
        raise ValueError("plan-path must end with .md")
    return rel.as_posix()


def check_plan_path(root, raw_path):
    """Verify a proposed plan path is untracked and ignored before writing or cleanup."""
    plan_rel = validate_plan_path(raw_path)
    execution = root / "local-docs" / "execution"
    if execution.exists() and (linked(execution) or not execution.is_dir()):
        raise ValueError("local-docs/execution must be a directory and never linked")
    target = root / plan_rel
    if target.exists() and linked(target):
        raise ValueError(f"{plan_rel} must not be a linked file")
    if run(root, ["git", "ls-files", "--", plan_rel]).strip():
        raise ValueError(f"{plan_rel} is tracked by Git; untrack it and ignore local-docs/ before saving a plan")
    git = shutil.which("git")
    if git is None:
        raise FileNotFoundError("git is not available on PATH")
    result = subprocess.run([git, "check-ignore", "--quiet", "--", plan_rel],
                            cwd=root, capture_output=True)
    if result.returncode == 1:
        raise ValueError(f"{plan_rel} is not ignored by Git; add local-docs/ to .gitignore before saving a plan")
    if result.returncode != 0:
        detail = result.stderr.decode("utf-8", "replace").strip() or f"exit {result.returncode}"
        raise ValueError(f"could not check Git ignore rules for {plan_rel}: {detail}")


def main():
    # A file name outside the console code page must not stop the report.
    sys.stdout.reconfigure(errors="backslashreplace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project_root", nargs="?", default=".", type=Path)
    parser.add_argument("--fix", action="store_true")
    parser.add_argument("--plan-path")
    parser.add_argument("--draft-digest", type=Path, metavar="DRAFT")
    args = parser.parse_args()
    if args.fix and args.plan_path is not None:
        parser.error("--plan-path is a read-only preflight; run cleanup separately with --fix")
    if args.draft_digest is not None:
        try:
            title, _, body = draft_parts(args.draft_digest.read_text(encoding="utf-8"))
        except OSError as error:
            parser.exit(2, f"cannot read draft: {error}\n")
        if title is None:
            parser.exit(2, "draft must start with <!-- title: ... -->\n")
        print(body_digest(body))
        return 0
    root = args.project_root.resolve()
    check = Check(root, args.fix)
    code = 2
    try:
        if run(root, ["git", "rev-parse", "--is-inside-work-tree"]).strip() != "true":
            raise ValueError("project root must be a Git work tree")
        local = root / "local-docs"
        if linked(local):
            raise ValueError("local-docs must not be a linked directory")
        if args.plan_path is not None:
            check_plan_path(root, args.plan_path)
        if local.exists():
            run(root, ["git", "check-ignore", "-q", "local-docs/"])
            if not local.is_dir():
                raise ValueError("local-docs must be a directory")
            check.inspect(local)
        code = 1 if check.remaining else 0
    except (OSError, subprocess.CalledProcessError, ValueError) as error:
        print(f"UNVERIFIED .: precondition or filesystem operation failed: {error}")
        check.counts["UNVERIFIED"] += 1
    print("Counts: " + ", ".join(f"{kind}={count}" for kind, count in check.counts.items()))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
