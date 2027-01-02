"""Install and update packaged playbook skills without a Git clone."""

from __future__ import annotations

import hashlib
import importlib.metadata
import json
import os
import re
import secrets
import shutil
import stat
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

PACKAGE_NAME = "eng-playbook"
MANIFEST_FILE = ".playbook-sync-manifest"
LICENSE_FILE = "PLAYBOOK_LICENSE"
VERSION_FILE = "PLAYBOOK_VERSION"
STAGING_PREFIX = ".playbook-staging-"
UVX_COMMAND = (
    "uvx --from git+https://github.com/acevedo-daniel/engineering-playbook@main "
    "playbook sync"
)

# Add old playbook skill names here when retiring or renaming a skill.
RETIRED_SKILLS: tuple[str, ...] = ()

NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")
RECORD_RE = re.compile(r"^([A-Za-z0-9][A-Za-z0-9._-]*)\t([0-9a-f]{64})$")
COMMIT_RE = re.compile(r"^[0-9a-f]{40}(?:[0-9a-f]{24})?$")


class SyncError(RuntimeError):
    """Raised when packaged source metadata or sync preconditions fail."""


@dataclass(frozen=True)
class SkillSource:
    commit_id: str
    skills: dict[str, dict[str, Path]]
    license_path: Path
    source_roots: tuple[Path, ...]


@dataclass(frozen=True)
class TargetPlan:
    target: Path
    missing: tuple[str, ...]
    outdated: tuple[str, ...]
    retire: tuple[str, ...]
    write_license: bool
    write_manifest: bool
    manifest_text: str


@dataclass(frozen=True)
class SyncPlan:
    targets: tuple[TargetPlan, ...]
    project_stamp: Path | None
    write_stamp: bool
    stamp_current: bool
    warnings: tuple[str, ...]
    problems: tuple[str, ...]
    check_items: tuple[str, ...]


@dataclass(frozen=True)
class SyncResult:
    exit_code: int
    stdout: tuple[str, ...]
    stderr: tuple[str, ...]


def is_link_or_junction(path: Path) -> bool:
    if path.is_symlink():
        return True
    is_junction = getattr(path, "is_junction", None)
    if is_junction is not None:
        return bool(is_junction())
    return False


def _lstat_mode(path: Path) -> int | None:
    try:
        return os.lstat(path).st_mode
    except OSError:
        return None


def is_regular_file(path: Path) -> bool:
    if is_link_or_junction(path):
        return False
    mode = _lstat_mode(path)
    return mode is not None and stat.S_ISREG(mode)


def is_plain_dir(path: Path) -> bool:
    if is_link_or_junction(path):
        return False
    mode = _lstat_mode(path)
    return mode is not None and stat.S_ISDIR(mode)


def path_exists_any(path: Path) -> bool:
    return _lstat_mode(path) is not None


def unsafe_reason(path: Path) -> str | None:
    if is_link_or_junction(path):
        return "is a link"
    if not is_plain_dir(path):
        return "is not a directory"
    stack = [path]
    while stack:
        current = stack.pop()
        try:
            with os.scandir(current) as entries:
                for entry in entries:
                    entry_path = Path(entry.path)
                    if is_link_or_junction(entry_path):
                        return "contains a link or special file"
                    mode = _lstat_mode(entry_path)
                    if mode is None:
                        return "contains a link or special file"
                    if stat.S_ISDIR(mode):
                        stack.append(entry_path)
                    elif not stat.S_ISREG(mode):
                        return "contains a link or special file"
        except OSError:
            return "contains an unreadable entry"
    return None


def file_digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def tree_digest_from_files(files: dict[str, Path]) -> str:
    items = sorted(
        ((rel, file_digest(src)) for rel, src in files.items()),
        key=lambda item: f"./{item[0]}".encode(),
    )
    payload = "".join(f"{digest}  ./{rel}\n" for rel, digest in items).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def tree_digest_dir(directory: Path) -> str:
    files: dict[str, Path] = {}
    stack = [directory]
    while stack:
        current = stack.pop()
        with os.scandir(current) as entries:
            for entry in entries:
                entry_path = Path(entry.path)
                if entry.is_dir(follow_symlinks=False):
                    stack.append(entry_path)
                elif entry.is_file(follow_symlinks=False):
                    rel = entry_path.relative_to(directory).as_posix()
                    files[rel] = entry_path
    return tree_digest_from_files(files)


def _strip_leading_parent_refs(parts: tuple[str, ...]) -> tuple[str, ...]:
    index = 0
    while index < len(parts) and parts[index] == "..":
        index += 1
    return parts[index:]


def load_packaged_source(package_name: str = PACKAGE_NAME) -> SkillSource:
    try:
        dist = importlib.metadata.distribution(package_name)
    except importlib.metadata.PackageNotFoundError as exc:
        raise SyncError(
            f"Cannot sync: package {package_name!r} is not installed. Run:\n  {UVX_COMMAND}"
        ) from exc

    raw_direct_url = dist.read_text("direct_url.json")
    commit_id = ""
    if raw_direct_url:
        try:
            direct_url = json.loads(raw_direct_url)
        except json.JSONDecodeError:
            direct_url = {}
        vcs_info = direct_url.get("vcs_info") if isinstance(direct_url, dict) else None
        if isinstance(vcs_info, dict):
            raw_commit = vcs_info.get("commit_id")
            if isinstance(raw_commit, str):
                commit_id = raw_commit.strip()

    if not COMMIT_RE.fullmatch(commit_id):
        raise SyncError(
            "Cannot sync: this installation does not come from a Git commit.\n"
            f"Install or update with:\n  {UVX_COMMAND}"
        )

    skills: dict[str, dict[str, Path]] = {}
    source_roots: set[Path] = set()
    license_path: Path | None = None

    for pkg_path in dist.files or ():
        parts = pkg_path.parts
        if "__pycache__" in parts:
            continue
        if (
            len(parts) == 3
            and parts[0].endswith(".dist-info")
            and parts[1] == "licenses"
            and parts[2] == "LICENSE"
        ):
            located = Path(pkg_path.locate()).resolve()
            if located.is_file():
                license_path = located
            continue

        stripped = _strip_leading_parent_refs(parts)
        if len(stripped) >= 3 and stripped[0] == "skills":
            skill_name = stripped[1]
            rel_path = "/".join(stripped[2:])
            located = Path(pkg_path.locate()).resolve()
            if located.is_file():
                skills.setdefault(skill_name, {})[rel_path] = located
                # Walk up from located file by len(stripped[1:]) segments to reach the skills/ root.
                root_candidate = located
                for _ in range(len(stripped) - 1):
                    root_candidate = root_candidate.parent
                source_roots.add(root_candidate.resolve())

    if license_path is None:
        raise SyncError("Cannot sync: packaged distribution is missing LICENSE.")
    if not skills:
        raise SyncError("Cannot sync: packaged distribution contains no skills.")

    return SkillSource(
        commit_id=commit_id,
        skills=skills,
        license_path=license_path,
        source_roots=tuple(sorted(source_roots)),
    )


def resolve_user_home() -> Path:
    if os.name == "nt":
        raw = os.environ.get("USERPROFILE") or os.environ.get("HOME")
    else:
        raw = os.environ.get("HOME")
    if not raw:
        raise SyncError("Cannot sync: home directory environment variable is not set.")
    return Path(raw)


def _format_manifest(records: dict[str, str]) -> str:
    lines = sorted(
        (f"{name}\t{digest}" for name, digest in records.items()),
        key=lambda line: line.encode("utf-8"),
    )
    return "\n".join(lines) + "\n"


def _parse_manifest(manifest_path: Path, problems: list[str]) -> dict[str, str]:
    recorded: dict[str, str] = {}
    if not path_exists_any(manifest_path):
        return recorded
    if not is_regular_file(manifest_path):
        problems.append(f"{manifest_path}: is not a regular file")
        return recorded
    try:
        text = manifest_path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        problems.append(f"{manifest_path}: cannot be read ({exc})")
        return recorded

    for line_number, line in enumerate(text.splitlines(), 1):
        match = RECORD_RE.fullmatch(line)
        if not match:
            problems.append(
                f"{manifest_path}:{line_number}: is not a skill<TAB>sha256 record"
            )
            continue
        name, digest = match.group(1), match.group(2)
        if name in recorded:
            problems.append(f"{manifest_path}:{line_number}: repeats {name}")
            continue
        recorded[name] = digest
    return recorded


def _is_inside_source(target: Path, source_roots: tuple[Path, ...]) -> bool:
    resolved_target = target.resolve()
    for root in source_roots:
        resolved_root = root.resolve()
        if resolved_target == resolved_root or resolved_target.is_relative_to(
            resolved_root
        ):
            return True
    return False


def _validate_retired(
    retired_skills: tuple[str, ...], shipped_skills: dict[str, dict[str, Path]]
) -> None:
    for name in retired_skills:
        if not NAME_RE.fullmatch(name) or name in shipped_skills:
            raise SyncError(f"Cannot sync: invalid retired skill name: {name}")


def _stamp_matches_commit(existing: str, commit_id: str) -> bool:
    return len(existing) >= 7 and commit_id.startswith(existing)


def plan_sync(
    source: SkillSource,
    targets: list[Path],
    *,
    project_stamp: Path | None = None,
    retired_skills: tuple[str, ...] = RETIRED_SKILLS,
) -> SyncPlan:
    _validate_retired(retired_skills, source.skills)

    for target in targets:
        if _is_inside_source(target, source.source_roots):
            raise SyncError(
                f"Cannot sync into the playbook skill source: {target.resolve()}"
            )

    license_bytes = source.license_path.read_bytes()
    license_digest = hashlib.sha256(license_bytes).hexdigest()
    skill_names = sorted(source.skills)
    source_digests = {
        name: tree_digest_from_files(source.skills[name]) for name in skill_names
    }

    problems: list[str] = []
    warnings: list[str] = []
    check_items: list[str] = []
    target_plans: list[TargetPlan] = []

    for target in targets:
        target_exists = path_exists_any(target)
        if target_exists:
            if is_link_or_junction(target):
                problems.append(f"{target}: is a link")
                continue
            if not is_plain_dir(target):
                problems.append(f"{target}: is not a directory")
                continue

        license_dest = target / LICENSE_FILE
        manifest_path = target / MANIFEST_FILE
        recorded = _parse_manifest(manifest_path, problems) if target_exists else {}

        write_license = False
        if target_exists and path_exists_any(license_dest):
            if not is_regular_file(license_dest):
                problems.append(f"{license_dest}: is not a regular file")
            elif license_dest.read_bytes() != license_bytes:
                recorded_license = recorded.get(LICENSE_FILE)
                if recorded_license is None:
                    problems.append(
                        f"{license_dest}: differs from the playbook LICENSE and was not installed by sync"
                    )
                    check_items.append(f"conflict {license_dest}")
                elif file_digest(license_dest) != recorded_license:
                    problems.append(
                        f"{license_dest}: has local changes since the last sync"
                    )
                    check_items.append(f"local-change {license_dest}")
                else:
                    write_license = True
                    check_items.append(f"outdated {license_dest}")
        else:
            write_license = True
            check_items.append(f"missing {license_dest}")

        records: dict[str, str] = {LICENSE_FILE: license_digest}
        missing: list[str] = []
        outdated: list[str] = []
        retire: list[str] = []

        for name in skill_names:
            records[name] = source_digests[name]
            destination = target / name
            if not target_exists or not path_exists_any(destination):
                missing.append(name)
                check_items.append(f"missing {destination}")
                continue
            reason = unsafe_reason(destination)
            if reason is not None:
                problems.append(f"{destination}: {reason}")
                check_items.append(f"conflict {destination}")
                continue
            current = tree_digest_dir(destination)
            recorded_digest = recorded.get(name)
            if current == source_digests[name]:
                continue
            if recorded_digest is not None and current == recorded_digest:
                outdated.append(name)
                check_items.append(f"outdated {destination}")
            elif recorded_digest is not None:
                problems.append(f"{destination}: has local changes since the last sync")
                check_items.append(f"local-change {destination}")
            else:
                problems.append(
                    f"{destination}: differs from the playbook and was not installed by sync"
                )
                check_items.append(f"conflict {destination}")

        for name in retired_skills:
            destination = target / name
            if not target_exists or not path_exists_any(destination):
                continue
            recorded_digest = recorded.get(name)
            if (
                recorded_digest is not None
                and unsafe_reason(destination) is None
                and tree_digest_dir(destination) == recorded_digest
            ):
                retire.append(name)
                check_items.append(f"retire {destination}")
            else:
                warnings.append(
                    f"{destination}: kept retired skill with local or unrecorded content"
                )

        managed_names = {LICENSE_FILE, *skill_names, *retired_skills}
        for name, digest in recorded.items():
            if name not in managed_names:
                records[name] = digest

        manifest_text = _format_manifest(records)
        existing_manifest = (
            manifest_path.read_text(encoding="utf-8")
            if target_exists and is_regular_file(manifest_path)
            else None
        )
        write_manifest = existing_manifest != manifest_text
        if write_manifest and existing_manifest is None:
            check_items.append(f"missing {manifest_path}")
        elif write_manifest:
            check_items.append(f"outdated {manifest_path}")

        target_plans.append(
            TargetPlan(
                target=target,
                missing=tuple(missing),
                outdated=tuple(outdated),
                retire=tuple(retire),
                write_license=write_license,
                write_manifest=write_manifest,
                manifest_text=manifest_text,
            )
        )

    write_stamp = False
    stamp_current = True
    if project_stamp is not None:
        if path_exists_any(project_stamp):
            if not is_regular_file(project_stamp):
                problems.append(f"{project_stamp}: is not a regular file")
                stamp_current = False
            else:
                existing_stamp = project_stamp.read_text(encoding="utf-8").strip()
                if existing_stamp != source.commit_id:
                    write_stamp = True
                    if not _stamp_matches_commit(existing_stamp, source.commit_id):
                        stamp_current = False
                        check_items.append(f"outdated {project_stamp}")
        else:
            write_stamp = True
            stamp_current = False
            check_items.append(f"missing {project_stamp}")

    return SyncPlan(
        targets=tuple(target_plans),
        project_stamp=project_stamp,
        write_stamp=write_stamp,
        stamp_current=stamp_current,
        warnings=tuple(warnings),
        problems=tuple(problems),
        check_items=tuple(check_items),
    )


def _cleanup_leftover_staging(target: Path) -> None:
    if not is_plain_dir(target):
        return
    with os.scandir(target) as entries:
        for entry in entries:
            if not entry.name.startswith(STAGING_PREFIX):
                continue
            entry_path = Path(entry.path)
            if is_plain_dir(entry_path):
                shutil.rmtree(entry_path)


def _copy_skill_files(skill_files: dict[str, Path], destination: Path) -> None:
    destination.mkdir(parents=True, exist_ok=True)
    for rel_posix, src in sorted(skill_files.items()):
        dest_file = destination.joinpath(*rel_posix.split("/"))
        dest_file.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest_file)


def _atomic_write_bytes(
    destination: Path,
    data: bytes,
    *,
    hook: Callable[[str], None] | None = None,
    label: str = "",
) -> None:
    tmp_path = destination.parent / f".playbook-tmp-{secrets.token_hex(6)}"
    try:
        tmp_path.write_bytes(data)
        if hook is not None:
            hook(f"before_{label}")
        os.replace(tmp_path, destination)
        if hook is not None:
            hook(f"after_{label}")
    finally:
        if path_exists_any(tmp_path):
            tmp_path.unlink(missing_ok=True)


def apply_plan(
    source: SkillSource,
    plan: SyncPlan,
    *,
    hook: Callable[[str], None] | None = None,
) -> tuple[str, ...]:
    stdout_lines: list[str] = []
    license_bytes = source.license_path.read_bytes()

    for target_plan in plan.targets:
        target = target_plan.target
        target.mkdir(parents=True, exist_ok=True)
        _cleanup_leftover_staging(target)

        skills_to_install = (*target_plan.missing, *target_plan.outdated)
        if skills_to_install or target_plan.retire:
            staging = target / f"{STAGING_PREFIX}{secrets.token_hex(6)}"
            staging_new = staging / "new"
            staging_old = staging / "old"
            staging_new.mkdir(parents=True, exist_ok=False)
            staging_old.mkdir(parents=True, exist_ok=False)

            for name in skills_to_install:
                _copy_skill_files(source.skills[name], staging_new / name)

            for name in target_plan.retire:
                dest = target / name
                if hook is not None:
                    hook(f"before_retire_{name}")
                os.replace(dest, staging_old / name)
                if hook is not None:
                    hook(f"after_retire_{name}")

            for name in skills_to_install:
                dest = target / name
                if path_exists_any(dest):
                    if hook is not None:
                        hook(f"before_move_old_{name}")
                    os.replace(dest, staging_old / name)
                    if hook is not None:
                        hook(f"after_move_old_{name}")
                if hook is not None:
                    hook(f"before_place_new_{name}")
                os.replace(staging_new / name, dest)
                if hook is not None:
                    hook(f"after_place_new_{name}")

            shutil.rmtree(staging)

        if target_plan.write_license:
            _atomic_write_bytes(
                target / LICENSE_FILE,
                license_bytes,
                hook=hook,
                label="license",
            )

        if target_plan.write_manifest:
            _atomic_write_bytes(
                target / MANIFEST_FILE,
                target_plan.manifest_text.encode("utf-8"),
                hook=hook,
                label="manifest",
            )

        stdout_lines.append(f"Synced {len(source.skills)} skills to {target}")

    if plan.project_stamp is not None and plan.write_stamp:
        _atomic_write_bytes(
            plan.project_stamp,
            f"{source.commit_id}\n".encode(),
            hook=hook,
            label="stamp",
        )

    return tuple(stdout_lines)


def run_sync(
    *,
    user: bool = False,
    project: Path | None = None,
    check: bool = False,
    source: SkillSource | None = None,
    retired_skills: tuple[str, ...] = RETIRED_SKILLS,
    hook: Callable[[str], None] | None = None,
) -> SyncResult:
    try:
        resolved_source = source if source is not None else load_packaged_source()
        if user:
            home = resolve_user_home()
            targets = [home / ".claude" / "skills", home / ".agents" / "skills"]
            project_stamp = None
        elif project is not None:
            targets = [project / ".agents" / "skills", project / ".claude" / "skills"]
            project_stamp = targets[0] / VERSION_FILE
        else:
            raise SyncError("Cannot sync: specify --user or --project PATH.")

        plan = plan_sync(
            resolved_source,
            targets,
            project_stamp=project_stamp,
            retired_skills=retired_skills,
        )
    except SyncError as exc:
        return SyncResult(exit_code=1, stdout=(), stderr=(str(exc),))

    stderr_lines = [f"Warning: {warning}" for warning in plan.warnings]

    if check:
        stdout_lines = list(plan.check_items)
        if plan.problems:
            stderr_lines.append("Cannot sync: these paths need attention:")
            stderr_lines.extend(f"  {problem}" for problem in plan.problems)
        has_pending = bool(plan.check_items or plan.problems or not plan.stamp_current)
        return SyncResult(
            exit_code=1 if has_pending else 0,
            stdout=tuple(stdout_lines),
            stderr=tuple(stderr_lines),
        )

    if plan.problems:
        stderr_lines.append(
            "Cannot sync: nothing was changed because these paths need attention:"
        )
        stderr_lines.extend(f"  {problem}" for problem in plan.problems)
        stderr_lines.append(
            "Move a local skill or conflicting file aside, reconcile its changes, or repair the manifest, then retry."
        )
        return SyncResult(exit_code=1, stdout=(), stderr=tuple(stderr_lines))

    stdout_lines = list(apply_plan(resolved_source, plan, hook=hook))
    return SyncResult(
        exit_code=0, stdout=tuple(stdout_lines), stderr=tuple(stderr_lines)
    )
