"""End-to-end CLI tests for check_local_docs.py ported from test_local_docs_cli.sh."""

from __future__ import annotations

import os
import stat
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECK_SCRIPT = ROOT / ".agents/skills/apply-playbook/scripts/check_local_docs.py"


def _git_env(base_dir: Path) -> dict[str, str]:
    config = base_dir / "gitconfig"
    config.write_text("", encoding="utf-8")
    env = {
        key: value for key, value in os.environ.items() if not key.startswith("GIT_")
    }
    env.update(GIT_CONFIG_GLOBAL=str(config), GIT_CONFIG_NOSYSTEM="1")
    return env


def _git(
    repo: Path, env: dict[str, str], *args: str
) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=repo,
        env=env,
        capture_output=True,
        encoding="utf-8",
        check=True,
    )


def _run_check(env: dict[str, str], *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(CHECK_SCRIPT), *args],
        env=env,
        capture_output=True,
        encoding="utf-8",
        check=False,
    )


def _set_old_mtime(path: Path, days_ago: int = 10) -> None:
    ts = time.time() - days_ago * 86400
    os.utime(path, (ts, ts))


def _create_link_or_junction(link_path: Path, target_path: Path) -> None:
    if os.name == "nt":
        cmd = subprocess.list2cmdline(
            ["mklink", "/J", str(link_path.resolve()), str(target_path.resolve())]
        )
        subprocess.run(cmd, shell=True, check=True, capture_output=True)
    else:
        link_path.symlink_to(target_path, target_is_directory=True)


def _install_fake_gh(bin_dir: Path) -> None:
    bin_dir.mkdir(parents=True, exist_ok=True)
    fake_py = bin_dir / "fake_gh.py"
    fake_py.write_text(
        "import json\n"
        "import sys\n\n"
        "args = sys.argv[1:]\n"
        'if args[:3] == ["pr", "view", "1"]:\n'
        '    print(json.dumps({"number": 1, "state": "MERGED", "url": "https://github.com/acme/app/pull/1",\n'
        '                      "headRefName": "merged-branch", "headRefOid": "a" * 40, "baseRefName": "main"}))\n'
        'elif args[:3] == ["issue", "view", "5"]:\n'
        '    print(json.dumps({"number": 5, "url": "https://github.com/acme/app/issues/5",\n'
        '                      "title": "Posted draft", "body": "Posted body", "projectItems": []}))\n'
        "else:\n"
        "    sys.exit(1)\n",
        encoding="utf-8",
        newline="\n",
    )
    if os.name == "nt":
        gh_cmd = bin_dir / "gh.cmd"
        gh_cmd.write_text(
            f'@"{sys.executable}" "%~dp0fake_gh.py" %*\r\n',
            encoding="utf-8",
        )
    else:
        gh_sh = bin_dir / "gh"
        gh_sh.write_text(
            f'#!/bin/sh\nexec "{sys.executable}" "$(dirname "$0")/fake_gh.py" "$@"\n',
            encoding="utf-8",
            newline="\n",
        )
        gh_sh.chmod(gh_sh.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)


def test_findings_and_tmp_cleanup_keep_protected_files(tmp_path: Path) -> None:
    env = _git_env(tmp_path)
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, env, "init", "-q")
    (repo / ".gitignore").write_text("local-docs/\n", encoding="utf-8", newline="\n")
    for sub in ("execution", "issues", "keep", "tmp/old"):
        (repo / "local-docs" / sub).mkdir(parents=True)
    (repo / "local-docs/stray.txt").write_text("stray\n", encoding="utf-8")
    (repo / "local-docs/keep/data.csv").write_text("private\n", encoding="utf-8")
    old_file = repo / "local-docs/tmp/old/file.txt"
    old_file.write_text("old\n", encoding="utf-8")
    _set_old_mtime(old_file)
    _set_old_mtime(old_file.parent)
    (repo / "local-docs/tmp/new.txt").write_text("fresh\n", encoding="utf-8")
    (repo / "local-docs/execution/invalid.md").write_text(
        "- **Plan status:** complete\n", encoding="utf-8"
    )

    dry = _run_check(env, str(repo))
    assert dry.returncode == 1, dry.stdout + dry.stderr
    assert "FINDING local-docs/stray.txt:" in dry.stdout
    assert "FINDING local-docs/execution/invalid.md: invalid Plan status" in dry.stdout
    assert old_file.is_file()

    fixed = _run_check(env, str(repo), "--fix")
    assert fixed.returncode == 1, fixed.stdout + fixed.stderr
    assert not (repo / "local-docs/tmp/old").exists()
    assert (repo / "local-docs/stray.txt").is_file()
    assert (repo / "local-docs/keep/data.csv").is_file()
    assert (repo / "local-docs/tmp/new.txt").is_file()


def test_unignored_tracked_exception_and_bare_repo_preconditions(
    tmp_path: Path,
) -> None:
    env = _git_env(tmp_path)

    # Not ignored
    not_ignored = tmp_path / "not-ignored"
    not_ignored.mkdir()
    _git(not_ignored, env, "init", "-q")
    old_txt = not_ignored / "local-docs/tmp/old.txt"
    old_txt.parent.mkdir(parents=True)
    old_txt.write_text("old\n", encoding="utf-8")
    _set_old_mtime(old_txt)
    assert _run_check(env, str(not_ignored), "--fix").returncode == 2
    assert old_txt.is_file()
    assert (
        _run_check(
            env,
            str(not_ignored),
            "--fix",
            "--plan-path",
            "local-docs/execution/first.md",
        ).returncode
        == 2
    )
    assert old_txt.is_file()

    # Empty repo without, then with, .gitignore
    empty = tmp_path / "empty"
    empty.mkdir()
    _git(empty, env, "init", "-q")
    assert _run_check(env, str(empty)).returncode == 0
    assert (
        _run_check(
            env, str(empty), "--plan-path", "local-docs/execution/first.md"
        ).returncode
        == 2
    )
    assert (
        _run_check(
            env, str(empty), "--fix", "--plan-path", "local-docs/execution/first.md"
        ).returncode
        == 2
    )
    assert not (empty / "local-docs").exists()

    (empty / ".gitignore").write_text("local-docs/\n", encoding="utf-8", newline="\n")
    _git(empty, env, "add", ".gitignore")
    _git(
        empty,
        env,
        "-c",
        "user.name=ci",
        "-c",
        "user.email=ci@example.invalid",
        "commit",
        "-qm",
        "gitignore",
    )
    assert (
        _run_check(
            env, str(empty), "--plan-path", "local-docs/execution/first.md"
        ).returncode
        == 0
    )
    assert (
        _run_check(
            env, str(empty), "--fix", "--plan-path", "local-docs/execution/first.md"
        ).returncode
        == 2
    )
    assert not (empty / "local-docs").exists()

    # Tracked plan file rejected
    tracked = tmp_path / "tracked"
    tracked.mkdir()
    _git(tracked, env, "init", "-q")
    (tracked / ".gitignore").write_text("local-docs/\n", encoding="utf-8", newline="\n")
    tracked_plan = tracked / "local-docs/execution/tracked.md"
    tracked_plan.parent.mkdir(parents=True)
    tracked_plan.write_text("- **Plan status:** draft\n", encoding="utf-8")
    _git(tracked, env, "add", ".gitignore")
    _git(tracked, env, "add", "-f", "local-docs/execution/tracked.md")
    _git(
        tracked,
        env,
        "-c",
        "user.name=ci",
        "-c",
        "user.email=ci@example.invalid",
        "commit",
        "-qm",
        "tracked",
    )
    tracked_res = _run_check(
        env, str(tracked), "--plan-path", "local-docs/execution/tracked.md"
    )
    assert tracked_res.returncode == 2
    assert "tracked by Git" in tracked_res.stdout
    assert (
        _run_check(
            env, str(tracked), "--fix", "--plan-path", "local-docs/execution/tracked.md"
        ).returncode
        == 2
    )

    # Negated gitignore exception
    exception_repo = tmp_path / "exception"
    exception_repo.mkdir()
    _git(exception_repo, env, "init", "-q")
    (exception_repo / ".gitignore").write_text(
        "local-docs/**\n!local-docs/execution/\n!local-docs/execution/unignored.md\n",
        encoding="utf-8",
        newline="\n",
    )
    assert (
        _run_check(
            env, str(exception_repo), "--plan-path", "local-docs/execution/other.md"
        ).returncode
        == 0
    )
    assert (
        _run_check(
            env, str(exception_repo), "--plan-path", "local-docs/execution/unignored.md"
        ).returncode
        == 2
    )
    assert (
        _run_check(
            env,
            str(exception_repo),
            "--fix",
            "--plan-path",
            "local-docs/execution/unignored.md",
        ).returncode
        == 2
    )

    # Bare repo is not a worktree
    bare = tmp_path / "not-worktree"
    bare.mkdir()
    _git(bare, env, "init", "-q", "--bare")
    assert _run_check(env, str(bare), "--fix").returncode == 2


def test_github_pr_issue_cleanup_and_linked_entry_protection(tmp_path: Path) -> None:
    env = _git_env(tmp_path)
    bin_dir = tmp_path / "bin"
    _install_fake_gh(bin_dir)
    env["PATH"] = f"{bin_dir}{os.pathsep}{env.get('PATH', '')}"

    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, env, "init", "-q")
    (repo / ".gitignore").write_text("local-docs/\n", encoding="utf-8", newline="\n")
    for sub in ("execution", "issues", "keep", "tmp/recent-child"):
        (repo / "local-docs" / sub).mkdir(parents=True)
    (repo / "local-docs/keep/data.csv").write_text("private\n", encoding="utf-8")

    head_sha = "a" * 40

    def write_plan(name: str, pr_num: int, extra: str = "") -> None:
        text = (
            "- **Plan status:** done\n"
            "## Deliveries\n"
            "| Delivery | Branch | PR title | Tasks | PR identity |\n"
            "| --- | --- | --- | --- | --- |\n"
            f"| 1 | `merged-branch` | title | 1 | acme/app#{pr_num}@{head_sha} -> main |\n"
            + extra
        )
        (repo / "local-docs/execution" / f"{name}.md").write_text(
            text, encoding="utf-8", newline="\n"
        )

    write_plan("merged", 1)
    write_plan("pending", 1, "| 2 | pending-other | title | 2 | |\n")
    write_plan("failed", 3)
    (repo / "local-docs/execution/body.txt").write_text("invalid\n", encoding="utf-8")

    posted = repo / "local-docs/issues/posted.md"
    posted.write_text(
        "<!-- title: Posted draft -->\nPosted body\n", encoding="utf-8", newline="\n"
    )
    digest_res = _run_check(env, "--draft-digest", str(posted))
    assert digest_res.returncode == 0
    digest = digest_res.stdout.strip()
    posted.write_text(
        f"<!-- title: Posted draft -->\n<!-- issue: acme/app#5 sha256={digest} tracker=none -->\nPosted body\n",
        encoding="utf-8",
        newline="\n",
    )
    (repo / "local-docs/issues/unposted.md").write_text(
        "<!-- title: Posted draft -->\nNew work that reuses an old title\n",
        encoding="utf-8",
        newline="\n",
    )

    recent_child = repo / "local-docs/tmp/recent-child"
    (recent_child / "new.txt").write_text("fresh\n", encoding="utf-8")
    _set_old_mtime(recent_child)

    link_path = repo / "local-docs/tmp/private-link"
    _create_link_or_junction(link_path, repo / "local-docs/keep")

    res = _run_check(env, str(repo), "--fix")
    assert res.returncode == 1, res.stdout + res.stderr
    assert "UNVERIFIED local-docs/execution/failed.md:" in res.stdout
    assert (
        "UNVERIFIED local-docs/execution/pending.md: no recorded PR identity for delivery 2"
        in res.stdout
    )
    assert not (repo / "local-docs/execution/merged.md").exists()
    assert not posted.exists()
    assert (repo / "local-docs/execution/pending.md").is_file()
    assert (repo / "local-docs/execution/failed.md").is_file()
    assert (repo / "local-docs/issues/unposted.md").is_file()
    assert (repo / "local-docs/execution/body.txt").is_file()
    assert (recent_child / "new.txt").is_file()
    assert link_path.is_dir()
    assert (repo / "local-docs/keep/data.csv").is_file()
