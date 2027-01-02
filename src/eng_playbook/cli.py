"""Command-line entry point for the engineering playbook."""

from __future__ import annotations

import argparse
from importlib.metadata import version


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
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    parser.parse_args(argv)
    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
