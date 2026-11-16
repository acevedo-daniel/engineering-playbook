"""Verify that referenced actions/<name>@v<N> majors are not behind latest releases."""

import os
import re
import subprocess
import sys
from pathlib import Path

ACTION_REF_RE = re.compile(r"actions/([A-Za-z0-9._-]+)@v(\d+)\b")
TAG_MAJOR_RE = re.compile(r"^v?(\d+)(?:\.|$)")


def list_tracked_files() -> list[Path]:
    result = subprocess.run(
        ["git", "ls-files", "-z"],
        check=True,
        capture_output=True,
    )
    paths = []
    for raw_path in result.stdout.split(b"\0"):
        if raw_path:
            paths.append(Path(os.fsdecode(raw_path)))
    return paths


def fetch_latest_major(action_name: str) -> tuple[int | None, str | None]:
    try:
        result = subprocess.run(
            [
                "gh",
                "api",
                f"repos/actions/{action_name}/releases/latest",
                "--jq",
                ".tag_name",
            ],
            capture_output=True,
            text=True,
        )
    except OSError as exc:
        return None, str(exc)

    if result.returncode != 0:
        detail = (result.stderr or result.stdout or f"exit {result.returncode}").strip()
        first_line = detail.splitlines()[0] if detail else f"exit {result.returncode}"
        return None, first_line

    tag = result.stdout.strip()
    match = TAG_MAJOR_RE.match(tag)
    if not match:
        return None, f"unexpected release tag {tag!r}"
    return int(match.group(1)), None


def main() -> int:
    references: list[tuple[str, int, str, int]] = []
    distinct_actions: set[str] = set()

    for relative in sorted(list_tracked_files()):
        if not relative.is_file():
            continue
        relative_text = relative.as_posix()
        text = relative.read_text(encoding="utf-8", errors="replace")
        for line_number, line in enumerate(text.splitlines(), 1):
            for match in ACTION_REF_RE.finditer(line):
                name = match.group(1)
                major = int(match.group(2))
                references.append((relative_text, line_number, name, major))
                distinct_actions.add(name)

    latest_majors: dict[str, int] = {}
    unverified: list[tuple[str, str]] = []
    for name in sorted(distinct_actions):
        latest, reason = fetch_latest_major(name)
        if latest is None:
            unverified.append((name, reason or "unknown error"))
        else:
            latest_majors[name] = latest

    outdated_count = 0
    for relative_text, line_number, name, major in references:
        latest = latest_majors.get(name)
        if latest is not None and major < latest:
            print(f"OUTDATED {relative_text}:{line_number} actions/{name}@v{major} (latest v{latest})")
            outdated_count += 1

    for name, reason in unverified:
        print(f"UNVERIFIED actions/{name}: {reason}")

    if unverified:
        return 2
    if outdated_count:
        return 1
    print(f"ok: {len(distinct_actions)} actions current")
    return 0


if __name__ == "__main__":
    sys.exit(main())
