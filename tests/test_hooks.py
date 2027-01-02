"""Tests for optional read-only prek Git hooks."""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _prek_executable() -> str:
    candidate = Path(sys.executable).parent / (
        "prek.exe" if os.name == "nt" else "prek"
    )
    if candidate.is_file():
        return str(candidate)
    found = shutil.which("prek")
    assert found is not None, "prek executable not found"
    return found


def _git_env(base_dir: Path) -> dict[str, str]:
    config = base_dir / "gitconfig"
    config.write_text("", encoding="utf-8")
    env = {
        key: value for key, value in os.environ.items() if not key.startswith("GIT_")
    }
    env.update(
        GIT_CONFIG_GLOBAL=str(config),
        GIT_CONFIG_NOSYSTEM="1",
        PREK_HOME=str(base_dir / "prek-home"),
    )
    venv_bin = str(Path(sys.executable).parent)
    env["PATH"] = f"{venv_bin}{os.pathsep}{env.get('PATH', '')}"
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
        check=False,
    )


def test_pyproject_prek_config_is_valid() -> None:
    result = subprocess.run(
        [_prek_executable(), "validate-config", str(ROOT / "pyproject.toml")],
        cwd=ROOT,
        capture_output=True,
        encoding="utf-8",
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_failing_hook_blocks_commit_and_preserves_partial_stage(tmp_path: Path) -> None:
    env = _git_env(tmp_path)
    repo = tmp_path / "repo"
    repo.mkdir()
    assert _git(repo, env, "init", "-q", "-b", "main").returncode == 0
    assert _git(repo, env, "config", "user.name", "Test").returncode == 0
    assert (
        _git(repo, env, "config", "user.email", "test@example.invalid").returncode == 0
    )

    (repo / "pyproject.toml").write_text(
        "[tool.prek]\n"
        'default_install_hook_types = ["pre-commit"]\n\n'
        "[[tool.prek.repos]]\n"
        'repo = "builtin"\n'
        "hooks = [\n"
        '    { id = "check-merge-conflict", args = ["--assume-in-merge"], stages = ["pre-commit"] },\n'
        "]\n",
        encoding="utf-8",
        newline="\n",
    )
    target = repo / "notes.txt"
    target.write_text("line 1\n", encoding="utf-8", newline="\n")
    assert _git(repo, env, "add", "pyproject.toml", "notes.txt").returncode == 0
    assert _git(repo, env, "commit", "-qm", "initial").returncode == 0
    head_before = _git(repo, env, "rev-parse", "HEAD").stdout.strip()

    # Hooks are opt-in: no pre-commit hook exists before install.
    assert not (repo / ".git/hooks/pre-commit").exists()

    install = subprocess.run(
        [_prek_executable(), "install"],
        cwd=repo,
        env=env,
        capture_output=True,
        encoding="utf-8",
        check=False,
    )
    assert install.returncode == 0, install.stdout + install.stderr
    assert (repo / ".git/hooks/pre-commit").is_file()

    # Stage a merge-conflict marker, then add a separate unstaged working-tree edit.
    staged_content = (
        "line 1\n"
        + "<" * 7
        + " HEAD\nconflict\n"
        + "=" * 7
        + "\n"
        + ">" * 7
        + " branch\n"
    )
    target.write_text(staged_content, encoding="utf-8", newline="\n")
    assert _git(repo, env, "add", "notes.txt").returncode == 0
    worktree_content = staged_content + "unstaged trailing edit\n"
    target.write_text(worktree_content, encoding="utf-8", newline="\n")

    index_before = _git(repo, env, "show", ":notes.txt").stdout
    commit_res = _git(repo, env, "commit", "-m", "should be blocked")
    assert commit_res.returncode != 0, commit_res.stdout + commit_res.stderr

    # Commit was blocked; HEAD, index, and working tree are all unchanged.
    assert _git(repo, env, "rev-parse", "HEAD").stdout.strip() == head_before
    assert _git(repo, env, "show", ":notes.txt").stdout == index_before
    assert target.read_text(encoding="utf-8") == worktree_content
