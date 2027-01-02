"""Tests for YAML, skill source, deleted-file, TOML, and Unicode checks in validate_playbook.py."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
VALIDATOR = ROOT / "scripts" / "validate_playbook.py"


class ValidatorFixture:
    def __init__(self, repo: Path) -> None:
        self.repo = repo
        config = repo / ".gitconfig-test"
        config.write_text("", encoding="utf-8")
        self.env = {
            key: value
            for key, value in os.environ.items()
            if not key.startswith("GIT_")
        }
        self.env.update(GIT_CONFIG_GLOBAL=str(config), GIT_CONFIG_NOSYSTEM="1")
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@example.invalid")
        self._seed_minimal_repo()

    def git(
        self, *args: str, input_bytes: bytes | None = None
    ) -> subprocess.CompletedProcess[bytes]:
        return subprocess.run(
            ["git", *args],
            cwd=self.repo,
            env=self.env,
            input=input_bytes,
            capture_output=True,
            check=True,
        )

    def write(self, relative: str, content: str, *, track: bool = True) -> Path:
        target = self.repo / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8", newline="\n")
        if track:
            self.git("add", "--", relative)
        return target

    def add_cacheinfo(
        self, mode: str, path: str, content: bytes = b"fixture\n"
    ) -> None:
        if mode == "160000":
            oid = self.git("rev-parse", "HEAD").stdout.decode("ascii").strip()
        else:
            oid = (
                self.git("hash-object", "-w", "--stdin", input_bytes=content)
                .stdout.decode("ascii")
                .strip()
            )
        self.git(
            "-c",
            "core.protectNTFS=false",
            "update-index",
            "--add",
            "--cacheinfo",
            f"{mode},{oid},{path}",
        )
        self.git("update-index", "--skip-worktree", path)

    def validate(self) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(VALIDATOR)],
            cwd=self.repo,
            env=self.env,
            capture_output=True,
            encoding="utf-8",
            check=False,
        )

    def _seed_minimal_repo(self) -> None:
        self.write("README.md", "# Repo\n")
        self.write("AGENTS.md", "# Rules\n")
        self.write("SOURCES.md", "# Sources\n")
        self.write("LICENSE", "MIT License\n")
        self.write("pyproject.toml", '[project]\nname = "example"\n')
        self.write(".agents/skills/setup-ci/assets/dependabot.yml", "version: 2\n")
        self.write(".agents/skills/setup-ci/assets/ci.template.yml", "name: CI\n")
        self.write(
            ".agents/skills/setup-ci/SKILL.md",
            "---\nname: setup-ci\ndescription: Configure CI.\n---\n\n# Setup CI\n",
        )
        self.write(
            ".agents/skills/apply-playbook/SKILL.md",
            "---\nname: apply-playbook\ndescription: Apply playbook.\n---\n\n# Apply Playbook\n",
        )
        github_assets = ".agents/skills/apply-playbook/assets/github"
        for name in (".gitignore", ".gitattributes", ".editorconfig"):
            content = "local-docs/\n" if name == ".gitignore" else "\n"
            self.write(name, content)
            header = "# TEMPLATE - .gitignore\n\n" if name == ".gitignore" else ""
            self.write(f"{github_assets}/{name}", header + content)
        self.git("commit", "-qm", "seed")


@pytest.fixture
def repo(tmp_path: Path) -> ValidatorFixture:
    return ValidatorFixture(tmp_path)


def test_minimal_seeded_repo_passes(repo: ValidatorFixture) -> None:
    result = repo.validate()
    assert result.returncode == 0, result.stderr


def test_valid_and_invalid_yaml_files(repo: ValidatorFixture) -> None:
    repo.write("config.yaml", "key: value\nitems:\n  - one\n")
    assert repo.validate().returncode == 0

    repo.write("broken.yml", "key: [unclosed\n")
    result = repo.validate()
    assert result.returncode == 1
    assert "broken.yml: invalid YAML:" in result.stderr


def test_skill_frontmatter_validation(repo: ValidatorFixture) -> None:
    repo.write(
        ".agents/skills/good-skill/SKILL.md",
        "---\nname: good-skill\ndescription: Valid skill.\nlicense: MIT\n"
        "compatibility: cross-platform\nmetadata:\n  tier: core\n"
        "allowed-tools: Bash\n---\n\n# Good skill\n",
    )
    assert repo.validate().returncode == 0

    repo.write(
        ".agents/skills/bad-key/SKILL.md",
        "---\nname: bad-key\ndescription: Valid.\nextra: nope\n---\n\n# Bad\n",
    )
    result = repo.validate()
    assert result.returncode == 1
    assert (
        ".agents/skills/bad-key/SKILL.md: disallowed frontmatter key(s): extra"
        in result.stderr
    )


def test_skill_frontmatter_invalid_yaml_and_non_mapping(repo: ValidatorFixture) -> None:
    repo.write(
        ".agents/skills/bad-yaml/SKILL.md",
        "---\nname: [unclosed\n---\n\n# Bad\n",
    )
    result = repo.validate()
    assert result.returncode == 1
    assert (
        ".agents/skills/bad-yaml/SKILL.md: invalid YAML frontmatter:" in result.stderr
    )

    repo.write(
        ".agents/skills/bad-yaml/SKILL.md",
        "---\n- not-a-mapping\n---\n\n# Bad\n",
    )
    result = repo.validate()
    assert result.returncode == 1
    assert (
        ".agents/skills/bad-yaml/SKILL.md: frontmatter must be a YAML mapping"
        in result.stderr
    )


def test_skill_source_rejects_link_and_submodule(repo: ValidatorFixture) -> None:
    repo.add_cacheinfo("120000", ".agents/skills/setup-ci/link", b"SKILL.md")
    result = repo.validate()
    assert result.returncode == 1
    assert ".agents/skills/setup-ci/link: skill source has a link" in result.stderr

    repo.git("reset", "-q", "--hard", "HEAD")
    repo.add_cacheinfo("160000", ".agents/skills/setup-ci/submod")
    result = repo.validate()
    assert result.returncode == 1
    assert (
        ".agents/skills/setup-ci/submod: skill source has a submodule" in result.stderr
    )


def test_skill_source_rejects_unsafe_paths(repo: ValidatorFixture) -> None:
    repo.add_cacheinfo("100644", ".agents/skills/setup-ci/caf\u00e9.md")
    result = repo.validate()
    assert result.returncode == 1
    assert "unsafe skill source path" in result.stderr

    repo.git("reset", "-q", "--hard", "HEAD")
    repo.add_cacheinfo("100644", ".agents/skills/setup-ci/trailing./file.md")
    result = repo.validate()
    assert result.returncode == 1
    assert "unsafe skill source path" in result.stderr


def test_skill_source_rejects_case_collisions_including_parents(
    repo: ValidatorFixture,
) -> None:
    repo.add_cacheinfo("100644", ".agents/skills/setup-ci/Notes/a.md")
    repo.add_cacheinfo("100644", ".agents/skills/setup-ci/notes/b.md")
    result = repo.validate()
    assert result.returncode == 1
    assert "paths differ only by case" in result.stderr


def test_skill_without_skill_md_and_missing_license_depend_on_pyproject(
    repo: ValidatorFixture,
) -> None:
    repo.write(".agents/skills/orphan/notes.md", "# Notes\n")
    result = repo.validate()
    assert result.returncode == 1
    assert ".agents/skills/orphan: skill is missing SKILL.md" in result.stderr

    repo.git("rm", "-q", "LICENSE")
    result = repo.validate()
    assert result.returncode == 1
    assert "LICENSE: missing regular LICENSE file" in result.stderr

    # Partial fixtures without pyproject.toml remain valid without LICENSE or SKILL.md.
    repo.git("rm", "-q", "pyproject.toml")
    result = repo.validate()
    assert result.returncode == 0, result.stderr


def test_unstaged_deletion_skips_content_read_but_keeps_required_errors(
    repo: ValidatorFixture,
) -> None:
    extra = repo.write("notes.txt", "hello\n")
    repo.git("commit", "-qm", "add notes")
    extra.unlink()
    assert repo.validate().returncode == 0

    (repo.repo / "LICENSE").unlink()
    result = repo.validate()
    assert result.returncode == 1
    assert "LICENSE: missing regular LICENSE file" in result.stderr


def test_toml_ascii_check(repo: ValidatorFixture) -> None:
    repo.write("settings.toml", 'title = "ascii"\n')
    assert repo.validate().returncode == 0

    repo.write("settings.toml", 'title = "caf\u00e9"\n')
    result = repo.validate()
    assert result.returncode == 1
    assert (
        "settings.toml:1: non-ASCII character in code or configuration" in result.stderr
    )


def test_deceptive_unicode_scanned_in_src_and_tests(repo: ValidatorFixture) -> None:
    repo.write("src/mod.py", '"""Clean."""\n')
    repo.write("tests/test_mod.py", '"""Clean."""\n')
    assert repo.validate().returncode == 0

    repo.write("src/mod.py", "# hidden \u202e bidi\n")
    repo.write("tests/test_mod.py", "# hidden \u200b zwsp\n")
    result = repo.validate()
    assert result.returncode == 1
    assert "src/mod.py:1:" in result.stderr
    assert "bidi control U+202E" in result.stderr
    assert "tests/test_mod.py:1:" in result.stderr
    assert "zero-width character U+200B" in result.stderr
