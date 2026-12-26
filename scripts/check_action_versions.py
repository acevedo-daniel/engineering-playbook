"""Verify that pinned CI versions are not behind the latest releases.

Covers actions/<name>@v<N> majors in tracked files and the major.minor of the
playwright@X.Y.Z package pinned in workflows. Patch releases are not reported.
"""

import os
import re
import subprocess
import sys
from pathlib import Path

ACTION_REF_RE = re.compile(r"actions/([A-Za-z0-9._-]+)@v(\d+)\b")
TAG_MAJOR_RE = re.compile(r"^v?(\d+)(?:\.|$)")
PLAYWRIGHT_PIN_RE = re.compile(r"(?<![\w/-])playwright@(\d+)\.(\d+)\.\d+\b")
TAG_MINOR_RE = re.compile(r"^v?(\d+)\.(\d+)(?:\.|$)")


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


def fetch_latest_tag(repository: str) -> tuple[str | None, str | None]:
    try:
        result = subprocess.run(
            [
                "gh",
                "api",
                f"repos/{repository}/releases/latest",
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

    return result.stdout.strip(), None


def fetch_latest_version(repository: str, pattern: re.Pattern[str]) -> tuple[tuple[int, ...] | None, str | None]:
    tag, reason = fetch_latest_tag(repository)
    if tag is None:
        return None, reason
    match = pattern.match(tag)
    if not match:
        return None, f"unexpected release tag {tag!r}"
    return tuple(int(part) for part in match.groups()), None


def main() -> int:
    references: list[tuple[str, int, str, int]] = []
    distinct_actions: set[str] = set()
    playwright_pins: list[tuple[str, int, tuple[int, int]]] = []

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
            if relative_text.startswith(".github/workflows/"):
                for match in PLAYWRIGHT_PIN_RE.finditer(line):
                    pin = (int(match.group(1)), int(match.group(2)))
                    playwright_pins.append((relative_text, line_number, pin))

    latest_majors: dict[str, int] = {}
    unverified: list[tuple[str, str]] = []
    for name in sorted(distinct_actions):
        latest, reason = fetch_latest_version(f"actions/{name}", TAG_MAJOR_RE)
        if latest is None:
            unverified.append((f"actions/{name}", reason or "unknown error"))
        else:
            latest_majors[name] = latest[0]

    outdated_count = 0
    for relative_text, line_number, name, major in references:
        latest = latest_majors.get(name)
        if latest is not None and major < latest:
            print(f"OUTDATED {relative_text}:{line_number} actions/{name}@v{major} (latest v{latest})")
            outdated_count += 1

    if playwright_pins:
        latest_pin, reason = fetch_latest_version("microsoft/playwright", TAG_MINOR_RE)
        if latest_pin is None:
            unverified.append(("playwright", reason or "unknown error"))
        else:
            for relative_text, line_number, pin in playwright_pins:
                if pin < latest_pin:
                    print(f"OUTDATED {relative_text}:{line_number} playwright@{pin[0]}.{pin[1]} "
                          f"(latest {latest_pin[0]}.{latest_pin[1]}; update SOURCES.md with it)")
                    outdated_count += 1

    for name, reason in unverified:
        print(f"UNVERIFIED {name}: {reason}")

    if unverified:
        return 2
    if outdated_count:
        return 1
    print(f"ok: {len(distinct_actions)} actions and {len(playwright_pins)} Playwright pins current")
    return 0


if __name__ == "__main__":
    sys.exit(main())
