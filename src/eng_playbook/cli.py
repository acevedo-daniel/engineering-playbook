"""Command-line entry point for the engineering playbook."""

from __future__ import annotations

import argparse
import sys
from importlib.metadata import version
from pathlib import Path

from eng_playbook.sync import run_sync


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="playbook",
        description="Install and update the engineering playbook skills.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"eng-playbook {version('eng-playbook')}",
    )

    subparsers = parser.add_subparsers(dest="command")
    sync_parser = subparsers.add_parser(
        "sync",
        help="Install or update playbook skills in user or project directories.",
    )
    target_group = sync_parser.add_mutually_exclusive_group(required=True)
    target_group.add_argument(
        "--user",
        action="store_true",
        help="Sync skills into ~/.claude/skills and ~/.agents/skills.",
    )
    target_group.add_argument(
        "--project",
        type=Path,
        metavar="PATH",
        help="Sync skills into PATH/.agents/skills and PATH/.claude/skills.",
    )
    sync_parser.add_argument(
        "--check",
        action="store_true",
        help="Report missing, outdated, or conflicting skills without writing.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "sync":
        result = run_sync(user=args.user, project=args.project, check=args.check)
        for line in result.stdout:
            print(line)
        for line in result.stderr:
            print(line, file=sys.stderr)
        return result.exit_code
    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
