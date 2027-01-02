"""Unit and recovery tests for eng_playbook.sync."""

from __future__ import annotations

import hashlib
import os
import shutil
import subprocess
from pathlib import Path

import pytest

from eng_playbook.cli import main
from eng_playbook.sync import (
    LICENSE_FILE,
    MANIFEST_FILE,
    STAGING_PREFIX,
    UVX_COMMAND,
    VERSION_FILE,
    SkillSource,
    file_digest,
    run_sync,
    tree_digest_dir,
)

FIXTURES = Path(__file__).resolve().parent / "fixtures" / "sync"
COMMIT_V1 = "1" * 40
COMMIT_V2 = "2" * 40


def make_source(
    root: Path,
    skills: dict[str, dict[str, str]],
    *,
    license_text: str = "MIT License\n",
    commit_id: str = COMMIT_V1,
) -> SkillSource:
    skills_root = root / "skills"
    skill_map: dict[str, dict[str, Path]] = {}
    for name, files in skills.items():
        skill_map[name] = {}
        for rel, content in files.items():
            path = skills_root / name / Path(*rel.split("/"))
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8", newline="\n")
            skill_map[name][rel] = path
    license_path = root / "LICENSE"
    license_path.parent.mkdir(parents=True, exist_ok=True)
    license_path.write_text(license_text, encoding="utf-8", newline="\n")
    return SkillSource(
        commit_id=commit_id,
        skills=skill_map,
        license_path=license_path,
        source_roots=(skills_root.resolve(),),
    )


def snapshot_tree(root: Path) -> list[tuple[str, str]]:
    if not root.exists():
        return []
    entries: list[tuple[str, str]] = []
    for path in sorted(root.rglob("*"), key=lambda p: p.relative_to(root).as_posix()):
        rel = path.relative_to(root).as_posix()
        if path.is_symlink():
            entries.append((rel, "symlink"))
        elif path.is_dir():
            entries.append((rel, "dir"))
        else:
            entries.append((rel, hashlib.sha256(path.read_bytes()).hexdigest()))
    return entries


def create_dir_link(link_path: Path, target_path: Path) -> None:
    if os.name == "nt":
        cmd = subprocess.list2cmdline(
            ["mklink", "/J", str(link_path.resolve()), str(target_path.resolve())]
        )
        subprocess.run(cmd, shell=True, check=True, capture_output=True)
    else:
        link_path.symlink_to(target_path, target_is_directory=True)


def test_committed_fixture_digests_match_sync_digest_format() -> None:
    expected_with = (FIXTURES / "manifest-with-license").read_text(encoding="utf-8")
    expected_without = (FIXTURES / "manifest-without-license").read_text(
        encoding="utf-8"
    )

    skill_digest = tree_digest_dir(FIXTURES / "sample-skill")
    license_digest = file_digest(FIXTURES / "LICENSE")

    assert f"sample-skill\t{skill_digest}\n" == expected_without
    assert (
        f"PLAYBOOK_LICENSE\t{license_digest}\nsample-skill\t{skill_digest}\n"
        == expected_with
    )


def test_committed_manifest_fixtures_both_upgrade_cleanly(tmp_path: Path) -> None:
    for fixture_name in ("manifest-with-license", "manifest-without-license"):
        project = tmp_path / fixture_name
        for target_rel in (".agents/skills", ".claude/skills"):
            target = project / target_rel
            target.mkdir(parents=True)
            shutil.copytree(FIXTURES / "sample-skill", target / "sample-skill")
            shutil.copy2(FIXTURES / "LICENSE", target / LICENSE_FILE)
            shutil.copy2(FIXTURES / fixture_name, target / MANIFEST_FILE)

        source = make_source(
            tmp_path / f"src-{fixture_name}",
            {
                "sample-skill": {
                    "SKILL.md": "---\nname: sample-skill\ndescription: Updated.\n---\n\n# Updated\n",
                    "notes.txt": "updated note\n",
                }
            },
            license_text=(FIXTURES / "LICENSE").read_text(encoding="utf-8"),
            commit_id=COMMIT_V2,
        )
        result = run_sync(project=project, source=source)
        assert result.exit_code == 0, result.stderr
        assert (project / ".agents/skills/sample-skill/notes.txt").read_text(
            encoding="utf-8"
        ) == "updated note\n"
        assert (project / ".agents/skills" / VERSION_FILE).read_text(
            encoding="utf-8"
        ) == f"{COMMIT_V2}\n"


def test_conflict_in_second_target_leaves_both_unchanged_and_creates_no_directory(
    tmp_path: Path,
) -> None:
    source = make_source(
        tmp_path / "src",
        {"alpha": {"SKILL.md": "---\nname: alpha\ndescription: Alpha.\n---\n"}},
    )
    project = tmp_path / "project"
    conflict_skill = project / ".claude" / "skills" / "alpha"
    conflict_skill.mkdir(parents=True)
    (conflict_skill / "SKILL.md").write_text("custom\n", encoding="utf-8")
    before = snapshot_tree(project)

    result = run_sync(project=project, source=source)
    assert result.exit_code == 1
    assert any("differs from the playbook" in line for line in result.stderr)
    assert not (project / ".agents").exists()
    assert snapshot_tree(project) == before


def test_check_never_writes_and_lists_missing_outdated_and_local_changes(
    tmp_path: Path,
) -> None:
    source_v1 = make_source(
        tmp_path / "src1",
        {
            "alpha": {"SKILL.md": "alpha v1\n"},
            "beta": {"SKILL.md": "beta v1\n"},
        },
        commit_id=COMMIT_V1,
    )
    project = tmp_path / "project"
    before_empty = snapshot_tree(project)

    # All missing on an empty project -> exit 1, nothing created.
    check_empty = run_sync(project=project, check=True, source=source_v1)
    assert check_empty.exit_code == 1
    assert not project.exists()
    assert snapshot_tree(project) == before_empty
    assert any("missing" in line and "alpha" in line for line in check_empty.stdout)

    # Real sync, then check is clean -> exit 0.
    assert run_sync(project=project, source=source_v1).exit_code == 0
    check_clean = run_sync(project=project, check=True, source=source_v1)
    assert check_clean.exit_code == 0
    assert check_clean.stdout == ()

    # Old short PLAYBOOK_VERSION prefix is accepted as current by --check.
    stamp = project / ".agents" / "skills" / VERSION_FILE
    stamp.write_text(f"{COMMIT_V1[:7]}\n", encoding="utf-8")
    assert run_sync(project=project, check=True, source=source_v1).exit_code == 0

    # Local edit on alpha + upstream update on beta + new gamma.
    (project / ".claude/skills/alpha/SKILL.md").write_text(
        "local edit\n", encoding="utf-8"
    )
    source_v2 = make_source(
        tmp_path / "src2",
        {
            "alpha": {"SKILL.md": "alpha v2\n"},
            "beta": {"SKILL.md": "beta v2\n"},
            "gamma": {"SKILL.md": "gamma v2\n"},
        },
        commit_id=COMMIT_V2,
    )
    before = snapshot_tree(project)
    check_diff = run_sync(project=project, check=True, source=source_v2)
    assert check_diff.exit_code == 1
    assert snapshot_tree(project) == before
    assert any("local-change" in line and "alpha" in line for line in check_diff.stdout)
    assert any("outdated" in line and "beta" in line for line in check_diff.stdout)
    assert any("missing" in line and "gamma" in line for line in check_diff.stdout)


def test_crash_recovery_at_every_write_point_and_local_edits_preserved(
    tmp_path: Path,
) -> None:
    source_v1 = make_source(
        tmp_path / "src1",
        {
            "alpha": {"SKILL.md": "alpha v1\n"},
            "beta": {"SKILL.md": "beta v1\n"},
        },
        license_text="MIT v1\n",
        commit_id=COMMIT_V1,
    )
    source_v2 = make_source(
        tmp_path / "src2",
        {
            "alpha": {"SKILL.md": "alpha v2\n"},
            "beta": {"SKILL.md": "beta v2\n"},
        },
        license_text="MIT v2\n",
        commit_id=COMMIT_V2,
    )

    # First collect every hook point hit during a full upgrade.
    probe_project = tmp_path / "probe"
    assert run_sync(project=probe_project, source=source_v1).exit_code == 0
    seen_points: list[str] = []
    assert (
        run_sync(
            project=probe_project, source=source_v2, hook=seen_points.append
        ).exit_code
        == 0
    )
    expected_points = [
        "before_move_old_alpha",
        "after_move_old_alpha",
        "before_place_new_alpha",
        "after_place_new_alpha",
        "before_license",
        "after_license",
        "before_manifest",
        "after_manifest",
        "before_stamp",
        "after_stamp",
    ]
    for point in expected_points:
        assert point in seen_points

    # Inject a crash at every single recorded hook occurrence, verify one rerun completes.
    for fail_index, label in enumerate(seen_points):
        project = tmp_path / f"crash-{fail_index}-{label}"
        assert run_sync(project=project, source=source_v1).exit_code == 0

        # Place an unrelated local skill that must survive every crash and recovery.
        local_skill = project / ".agents" / "skills" / "custom-local"
        local_skill.mkdir(parents=True)
        (local_skill / "SKILL.md").write_text("keep me\n", encoding="utf-8")

        counter = {"n": 0}

        def crash_at(
            point: str,
            target_index: int = fail_index,
            state: dict[str, int] = counter,
        ) -> None:
            if state["n"] == target_index:
                raise OSError(f"simulated crash at {point}")
            state["n"] += 1

        with pytest.raises(OSError, match="simulated crash"):
            run_sync(project=project, source=source_v2, hook=crash_at)

        # One rerun completes cleanly with no leftover staging directories.
        recovered = run_sync(project=project, source=source_v2)
        assert recovered.exit_code == 0, (fail_index, label, recovered.stderr)
        assert (local_skill / "SKILL.md").read_text(encoding="utf-8") == "keep me\n"
        for target_rel in (".agents/skills", ".claude/skills"):
            target = project / target_rel
            assert not list(target.glob(f"{STAGING_PREFIX}*"))
            assert (target / "alpha" / "SKILL.md").read_text(
                encoding="utf-8"
            ) == "alpha v2\n"
            assert (target / "beta" / "SKILL.md").read_text(
                encoding="utf-8"
            ) == "beta v2\n"
            assert (target / LICENSE_FILE).read_text(encoding="utf-8") == "MIT v2\n"
        assert (project / ".agents/skills" / VERSION_FILE).read_text(
            encoding="utf-8"
        ) == f"{COMMIT_V2}\n"


def test_preserves_unknown_manifest_records_and_handles_retired_skills(
    tmp_path: Path,
) -> None:
    source_v1 = make_source(
        tmp_path / "src1",
        {
            "alpha": {"SKILL.md": "alpha v1\n"},
            "old-skill": {"SKILL.md": "old v1\n"},
        },
        commit_id=COMMIT_V1,
    )
    project = tmp_path / "project"
    assert run_sync(project=project, source=source_v1).exit_code == 0

    # Add an unknown manifest record in both targets and modify old-skill in .claude only.
    for target_rel in (".agents/skills", ".claude/skills"):
        manifest = project / target_rel / MANIFEST_FILE
        manifest.write_text(
            manifest.read_text(encoding="utf-8") + f"other-pack\t{'a' * 64}\n",
            encoding="utf-8",
            newline="\n",
        )
    (project / ".claude/skills/old-skill/SKILL.md").write_text(
        "local edit\n", encoding="utf-8"
    )

    source_v2 = make_source(
        tmp_path / "src2",
        {"alpha": {"SKILL.md": "alpha v2\n"}},
        commit_id=COMMIT_V2,
    )
    result = run_sync(project=project, source=source_v2, retired_skills=("old-skill",))
    assert result.exit_code == 0, result.stderr
    assert any("kept retired skill" in line for line in result.stderr)
    assert not (project / ".agents/skills/old-skill").exists()
    assert (project / ".claude/skills/old-skill/SKILL.md").read_text(
        encoding="utf-8"
    ) == "local edit\n"
    for target_rel in (".agents/skills", ".claude/skills"):
        manifest_text = (project / target_rel / MANIFEST_FILE).read_text(
            encoding="utf-8"
        )
        assert f"other-pack\t{'a' * 64}" in manifest_text
        assert "old-skill\t" not in manifest_text


def test_rejects_links_malformed_manifest_and_target_inside_source(
    tmp_path: Path,
) -> None:
    source = make_source(
        tmp_path / "src",
        {"alpha": {"SKILL.md": "alpha\n"}},
    )

    # Target inside packaged source is rejected.
    inside = run_sync(project=tmp_path / "src" / "skills", source=source)
    assert inside.exit_code == 1
    assert any("playbook skill source" in line for line in inside.stderr)

    # Link or junction in target skill is rejected.
    project = tmp_path / "linked"
    real_dir = tmp_path / "real-dir"
    real_dir.mkdir()
    (real_dir / "SKILL.md").write_text("alpha\n", encoding="utf-8")
    (project / ".agents/skills").mkdir(parents=True)
    create_dir_link(project / ".agents/skills/alpha", real_dir)
    linked_result = run_sync(project=project, source=source)
    assert linked_result.exit_code == 1
    assert any("is a link" in line for line in linked_result.stderr)

    # Malformed and repeated manifest records are rejected.
    bad_project = tmp_path / "bad-manifest"
    (bad_project / ".agents/skills").mkdir(parents=True)
    (bad_project / ".agents/skills" / MANIFEST_FILE).write_text(
        f"alpha\t{'a' * 64}\nalpha\t{'b' * 64}\nnot a valid record\n",
        encoding="utf-8",
        newline="\n",
    )
    bad_result = run_sync(project=bad_project, source=source)
    assert bad_result.exit_code == 1
    assert any("repeats alpha" in line for line in bad_result.stderr)
    assert any("is not a skill<TAB>sha256 record" in line for line in bad_result.stderr)


def test_leftover_staging_dir_removed_but_linked_staging_untouched(
    tmp_path: Path,
) -> None:
    source = make_source(
        tmp_path / "src",
        {"alpha": {"SKILL.md": "alpha\n"}},
    )
    project = tmp_path / "project"
    target = project / ".agents/skills"
    leftover = target / f"{STAGING_PREFIX}old123"
    leftover.mkdir(parents=True)
    (leftover / "stale.txt").write_text("stale\n", encoding="utf-8")

    protected = tmp_path / "keep-me"
    protected.mkdir()
    (protected / "secret.txt").write_text("intact\n", encoding="utf-8")
    create_dir_link(target / f"{STAGING_PREFIX}link", protected)

    result = run_sync(project=project, source=source)
    assert result.exit_code == 0, result.stderr
    assert not leftover.exists()
    assert (protected / "secret.txt").read_text(encoding="utf-8") == "intact\n"


def test_editable_install_exits_one_with_uvx_command(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    code = main(["sync", "--project", str(tmp_path / "demo")])
    assert code == 1
    captured = capsys.readouterr()
    assert UVX_COMMAND in captured.err
    assert not (tmp_path / "demo").exists()


def test_user_install_and_idempotent_rerun(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    home = tmp_path / "home"
    home.mkdir()
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("USERPROFILE", str(home))
    source = make_source(
        tmp_path / "src",
        {"alpha": {"SKILL.md": "alpha\n", ".tracked-dotfile": "tracked\n"}},
    )

    first = run_sync(user=True, source=source)
    assert first.exit_code == 0, first.stderr
    assert (home / ".claude/skills/alpha/.tracked-dotfile").is_file()
    assert (home / ".agents/skills/alpha/.tracked-dotfile").is_file()
    assert not (home / ".agents/skills" / VERSION_FILE).exists()

    before = snapshot_tree(home)
    second = run_sync(user=True, source=source)
    assert second.exit_code == 0, second.stderr
    assert snapshot_tree(home) == before


def test_adopts_identical_unrecorded_copies(tmp_path: Path) -> None:
    source = make_source(
        tmp_path / "src",
        {"alpha": {"SKILL.md": "alpha\n"}},
    )
    project = tmp_path / "project"
    preexisting = project / ".agents/skills/alpha"
    preexisting.mkdir(parents=True)
    (preexisting / "SKILL.md").write_text("alpha\n", encoding="utf-8", newline="\n")

    result = run_sync(project=project, source=source)
    assert result.exit_code == 0, result.stderr
    manifest = (project / ".agents/skills" / MANIFEST_FILE).read_text(encoding="utf-8")
    assert "alpha\t" in manifest
    assert f"{LICENSE_FILE}\t" in manifest


def test_ignored_looking_file_in_installation_is_local_change(tmp_path: Path) -> None:
    source_v1 = make_source(tmp_path / "src1", {"alpha": {"SKILL.md": "v1\n"}})
    source_v2 = make_source(
        tmp_path / "src2", {"alpha": {"SKILL.md": "v2\n"}}, commit_id=COMMIT_V2
    )
    project = tmp_path / "project"
    assert run_sync(project=project, source=source_v1).exit_code == 0

    (project / ".claude/skills/alpha/.env").write_text(
        "SECRET=local\n", encoding="utf-8"
    )
    before = snapshot_tree(project)
    result = run_sync(project=project, source=source_v2)
    assert result.exit_code == 1
    assert any("has local changes" in line for line in result.stderr)
    assert snapshot_tree(project) == before


def test_update_adds_and_deletes_skill_files_and_updates_license(
    tmp_path: Path,
) -> None:
    source_v1 = make_source(
        tmp_path / "src1",
        {"alpha": {"SKILL.md": "v1\n"}},
        license_text="MIT v1\n",
        commit_id=COMMIT_V1,
    )
    source_v2 = make_source(
        tmp_path / "src2",
        {"alpha": {"SKILL.md": "v2\n", "added.md": "added\n"}},
        license_text="MIT v2\n",
        commit_id=COMMIT_V2,
    )
    source_v3 = make_source(
        tmp_path / "src3",
        {"alpha": {"SKILL.md": "v3\n"}},
        license_text="MIT v2\n",
        commit_id="3" * 40,
    )
    project = tmp_path / "project"
    assert run_sync(project=project, source=source_v1).exit_code == 0
    assert run_sync(project=project, source=source_v2).exit_code == 0
    assert (project / ".claude/skills/alpha/added.md").is_file()
    assert (project / ".claude/skills" / LICENSE_FILE).read_text(
        encoding="utf-8"
    ) == "MIT v2\n"

    assert run_sync(project=project, source=source_v3).exit_code == 0
    assert not (project / ".claude/skills/alpha/added.md").exists()


def test_local_edit_in_second_target_stops_before_first_changes(tmp_path: Path) -> None:
    source_v1 = make_source(tmp_path / "src1", {"alpha": {"SKILL.md": "v1\n"}})
    source_v2 = make_source(
        tmp_path / "src2", {"alpha": {"SKILL.md": "v2\n"}}, commit_id=COMMIT_V2
    )
    project = tmp_path / "project"
    assert run_sync(project=project, source=source_v1).exit_code == 0

    (project / ".claude/skills/alpha/SKILL.md").write_text("mine\n", encoding="utf-8")
    before = snapshot_tree(project)
    result = run_sync(project=project, source=source_v2)
    assert result.exit_code == 1
    assert any("has local changes" in line for line in result.stderr)
    assert snapshot_tree(project) == before


def test_conflicting_and_non_file_license_rejected(tmp_path: Path) -> None:
    source = make_source(tmp_path / "src", {"alpha": {"SKILL.md": "v1\n"}})
    project = tmp_path / "project"
    assert run_sync(project=project, source=source).exit_code == 0

    claude_lic = project / ".claude/skills" / LICENSE_FILE
    claude_manifest = project / ".claude/skills" / MANIFEST_FILE
    claude_lic.write_text("custom license\n", encoding="utf-8")
    before = snapshot_tree(project)
    res_edited = run_sync(project=project, source=source)
    assert res_edited.exit_code == 1
    assert any(
        "has local changes since the last sync" in line for line in res_edited.stderr
    )
    assert snapshot_tree(project) == before

    # Without a PLAYBOOK_LICENSE record, a differing file is reported as not installed by sync.
    manifest_lines = [
        line
        for line in claude_manifest.read_text(encoding="utf-8").splitlines()
        if not line.startswith(f"{LICENSE_FILE}\t")
    ]
    claude_manifest.write_text("\n".join(manifest_lines) + "\n", encoding="utf-8")
    res_unrecorded = run_sync(project=project, source=source)
    assert res_unrecorded.exit_code == 1
    assert any("was not installed by sync" in line for line in res_unrecorded.stderr)

    # A directory in place of PLAYBOOK_LICENSE is rejected as not a regular file.
    claude_lic.unlink()
    claude_lic.mkdir()
    res_dir = run_sync(project=project, source=source)
    assert res_dir.exit_code == 1
    assert any("is not a regular file" in line for line in res_dir.stderr)


def test_bundled_skill_scripts_run_without_eng_playbook(tmp_path: Path) -> None:
    repo_root = Path(__file__).resolve().parents[1]
    skills_root = repo_root / ".agents" / "skills"
    skill_map: dict[str, dict[str, Path]] = {}
    for skill_dir in sorted(skills_root.iterdir()):
        if not skill_dir.is_dir():
            continue
        skill_map[skill_dir.name] = {
            path.relative_to(skill_dir).as_posix(): path
            for path in sorted(skill_dir.rglob("*"))
            if path.is_file() and "__pycache__" not in path.parts
        }
    source = SkillSource(
        commit_id=COMMIT_V1,
        skills=skill_map,
        license_path=repo_root / "LICENSE",
        source_roots=(skills_root.resolve(),),
    )
    project = tmp_path / "synced-project"
    assert run_sync(project=project, source=source).exit_code == 0

    import sys

    for rel_script in (
        ".agents/skills/apply-playbook/scripts/check_local_docs.py",
        ".agents/skills/git-delivery/scripts/check_branch_cleanup.py",
        ".agents/skills/build-ui/scripts/check_ui_review.py",
    ):
        script_path = project / rel_script
        assert script_path.is_file()
        result = subprocess.run(
            [sys.executable, "-I", str(script_path), "--help"],
            capture_output=True,
            encoding="utf-8",
            check=False,
        )
        assert result.returncode == 0, (rel_script, result.stdout, result.stderr)
