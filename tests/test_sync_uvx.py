"""End-to-end test installing skills through uvx from a disposable Git repository."""

from __future__ import annotations

import os
import shutil
import subprocess
import tarfile
from io import BytesIO
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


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
) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(
        ["git", *args],
        cwd=repo,
        env=env,
        capture_output=True,
        check=True,
    )


def _archive_tree(repo: Path, env: dict[str, str], sha: str, dest: Path) -> None:
    archive = _git(
        repo, env, "archive", "--format=tar", sha, "--", ".agents/skills", "LICENSE"
    ).stdout
    with tarfile.open(fileobj=BytesIO(archive), mode="r:") as tar:
        tar.extractall(dest, filter="data")


def _tree_files(root: Path) -> dict[str, bytes]:
    return {
        path.relative_to(root).as_posix(): path.read_bytes()
        for path in sorted(root.rglob("*"))
        if path.is_file()
    }


def test_uvx_sync_from_repo_with_space_matches_git_archive_and_is_idempotent(
    tmp_path: Path,
) -> None:
    env = _git_env(tmp_path)
    repo = tmp_path / "playbook repo"
    repo.mkdir()

    tracked = _git(ROOT, env, "ls-files", "-z").stdout.split(b"\0")
    for raw in tracked:
        if not raw:
            continue
        rel = Path(os.fsdecode(raw))
        src = ROOT / rel
        if not src.is_file():
            continue
        dst = repo / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)

    _git(repo, env, "init", "-q", "-b", "main")
    _git(repo, env, "config", "core.autocrlf", "false")
    _git(repo, env, "config", "user.name", "Test")
    _git(repo, env, "config", "user.email", "test@example.invalid")
    _git(repo, env, "add", "-A")
    _git(repo, env, "commit", "-qm", "snapshot")
    sha = _git(repo, env, "rev-parse", "HEAD").stdout.decode("ascii").strip()

    home = tmp_path / "user home"
    project = tmp_path / "target project"
    home.mkdir()
    uv_cache = tmp_path / "uv-cache"
    run_env = dict(env)
    run_env.update(
        HOME=str(home),
        USERPROFILE=str(home),
        UV_CACHE_DIR=str(uv_cache),
    )

    repo_url = repo.resolve().as_uri()
    from_spec = f"git+{repo_url}@{sha}"

    def run_uvx(*args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            ["uvx", "--from", from_spec, "playbook", *args],
            env=run_env,
            capture_output=True,
            encoding="utf-8",
            check=False,
        )

    expected = tmp_path / "expected"
    expected.mkdir()
    _archive_tree(repo, env, sha, expected)
    expected_skills = _tree_files(expected / ".agents" / "skills")
    expected_license = (expected / "LICENSE").read_bytes()

    # Project install
    res = run_uvx("sync", "--project", str(project))
    assert res.returncode == 0, res.stdout + res.stderr

    for target_rel in (".agents/skills", ".claude/skills"):
        target = project / target_rel
        assert (target / "PLAYBOOK_LICENSE").read_bytes() == expected_license
        installed_skills = {
            rel: data for rel, data in _tree_files(target).items() if "/" in rel
        }
        assert installed_skills == expected_skills

    assert (project / ".agents/skills/PLAYBOOK_VERSION").read_text(
        encoding="utf-8"
    ) == f"{sha}\n"

    # Check mode reports clean (exit 0) and rerun makes no changes.
    check_res = run_uvx("sync", "--project", str(project), "--check")
    assert check_res.returncode == 0, check_res.stdout + check_res.stderr
    assert check_res.stdout == ""

    before_agents = _tree_files(project / ".agents/skills")
    before_claude = _tree_files(project / ".claude/skills")
    rerun_res = run_uvx("sync", "--project", str(project))
    assert rerun_res.returncode == 0, rerun_res.stdout + rerun_res.stderr
    assert _tree_files(project / ".agents/skills") == before_agents
    assert _tree_files(project / ".claude/skills") == before_claude

    # User install
    user_res = run_uvx("sync", "--user")
    assert user_res.returncode == 0, user_res.stdout + user_res.stderr
    for target_rel in (".claude/skills", ".agents/skills"):
        target = home / target_rel
        assert (target / "PLAYBOOK_LICENSE").read_bytes() == expected_license
        installed_skills = {
            rel: data for rel, data in _tree_files(target).items() if "/" in rel
        }
        assert installed_skills == expected_skills
