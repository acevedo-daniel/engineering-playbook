"""Temporary interoperability tests between legacy shell installers and playbook sync."""

from __future__ import annotations

import os
import shutil
import subprocess
from pathlib import Path

import pytest

from eng_playbook.sync import SkillSource, run_sync

ROOT = Path(__file__).resolve().parents[1]


def _find_bash() -> str:
    if os.name == "nt":
        result = subprocess.run(
            ["git", "--exec-path"],
            capture_output=True,
            encoding="utf-8",
            check=False,
        )
        if result.returncode == 0 and result.stdout.strip():
            exec_path = Path(result.stdout.strip())
            for parent in (exec_path, *exec_path.parents):
                candidate = parent / "bin" / "bash.exe"
                if candidate.is_file():
                    return str(candidate)
        raise AssertionError("Git Bash (bin/bash.exe) not found via Git for Windows")
    bash = shutil.which("bash")
    assert bash is not None, "bash not found in PATH"
    return bash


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


def _source_from_repo(repo: Path, env: dict[str, str]) -> SkillSource:
    sha = _git(repo, env, "rev-parse", "HEAD").stdout.decode("ascii").strip()
    skills_root = repo / ".agents" / "skills"
    skill_map: dict[str, dict[str, Path]] = {}
    for skill_dir in sorted(skills_root.iterdir()):
        if not skill_dir.is_dir():
            continue
        skill_map[skill_dir.name] = {
            path.relative_to(skill_dir).as_posix(): path
            for path in sorted(skill_dir.rglob("*"))
            if path.is_file() and "__pycache__" not in path.parts
        }
    return SkillSource(
        commit_id=sha,
        skills=skill_map,
        license_path=repo / "LICENSE",
        source_roots=(skills_root.resolve(),),
    )


def _run_shell_installer(
    runner: str, playbook: Path, project: Path, home: Path, env: dict[str, str]
) -> subprocess.CompletedProcess[str]:
    run_env = dict(env)
    run_env.update(HOME=str(home), USERPROFILE=str(home))
    if runner == "bash":
        cmd = [
            _find_bash(),
            str(playbook / "scripts/sync-skills.sh"),
            "--project",
            str(project),
        ]
    else:
        pwsh = shutil.which("pwsh")
        assert pwsh is not None, "pwsh not found in PATH"
        cmd = [
            pwsh,
            "-NoProfile",
            "-NonInteractive",
            "-File",
            str(playbook / "scripts/sync-skills.ps1"),
            "-Project",
            str(project),
        ]
    return subprocess.run(
        cmd, env=run_env, capture_output=True, encoding="utf-8", check=False
    )


@pytest.mark.parametrize("runner", ["bash", "pwsh"])
def test_shell_installer_and_playbook_sync_roundtrip(
    tmp_path: Path, runner: str
) -> None:
    env = _git_env(tmp_path)
    playbook = tmp_path / "playbook"
    playbook.mkdir()
    shutil.copytree(ROOT / "scripts", playbook / "scripts")
    shutil.copytree(ROOT / ".agents", playbook / ".agents")
    shutil.copy2(ROOT / "LICENSE", playbook / "LICENSE")

    _git(playbook, env, "init", "-q", "-b", "main")
    _git(playbook, env, "config", "core.autocrlf", "false")
    _git(playbook, env, "config", "user.name", "Test")
    _git(playbook, env, "config", "user.email", "test@example.invalid")
    _git(playbook, env, "add", "-A")
    _git(playbook, env, "commit", "-qm", "v1")

    home = tmp_path / "home"
    home.mkdir()
    project = tmp_path / "project"
    project.mkdir()

    # 1. Install with the legacy shell installer.
    res1 = _run_shell_installer(runner, playbook, project, home, env)
    assert res1.returncode == 0, res1.stdout + res1.stderr

    # 2. Update the playbook and sync with playbook sync.
    skill_md = playbook / ".agents/skills/write-tests/SKILL.md"
    skill_md.write_text(
        skill_md.read_text(encoding="utf-8") + "\n<!-- v2 -->\n",
        encoding="utf-8",
        newline="\n",
    )
    _git(playbook, env, "add", "-A")
    _git(playbook, env, "commit", "-qm", "v2")
    sha_v2 = _git(playbook, env, "rev-parse", "HEAD").stdout.decode("ascii").strip()

    res2 = run_sync(project=project, source=_source_from_repo(playbook, env))
    assert res2.exit_code == 0, res2.stderr
    assert "<!-- v2 -->" in (project / ".claude/skills/write-tests/SKILL.md").read_text(
        encoding="utf-8"
    )
    assert (project / ".agents/skills/PLAYBOOK_VERSION").read_text(
        encoding="utf-8"
    ).strip() == sha_v2

    # 3. Update the playbook again and sync with the legacy shell installer.
    skill_md.write_text(
        skill_md.read_text(encoding="utf-8") + "<!-- v3 -->\n",
        encoding="utf-8",
        newline="\n",
    )
    _git(playbook, env, "add", "-A")
    _git(playbook, env, "commit", "-qm", "v3")
    short_v3 = (
        _git(playbook, env, "rev-parse", "--short", "HEAD")
        .stdout.decode("ascii")
        .strip()
    )

    res3 = _run_shell_installer(runner, playbook, project, home, env)
    assert res3.returncode == 0, res3.stdout + res3.stderr
    assert "<!-- v3 -->" in (project / ".agents/skills/write-tests/SKILL.md").read_text(
        encoding="utf-8"
    )
    assert (project / ".agents/skills/PLAYBOOK_VERSION").read_text(
        encoding="utf-8"
    ).strip() == short_v3
