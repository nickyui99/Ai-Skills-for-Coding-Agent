#!/usr/bin/env python3
"""Validate Git commit messages against this repository's convention."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from collections.abc import Sequence

ALLOWED_TYPES = (
    "build",
    "chore",
    "ci",
    "docs",
    "feat",
    "fix",
    "perf",
    "refactor",
    "revert",
    "style",
    "test",
)
MAX_HEADER_LENGTH = 100
HEADER_PATTERN = re.compile(
    rf"^(?P<type>{'|'.join(ALLOWED_TYPES)})"
    r"(?:\((?P<scope>[a-z0-9][a-z0-9._/-]*)\))?"
    r"(?P<breaking>!)?: (?P<description>\S(?:.*\S)?)$"
)
BREAKING_PREFIXES = ("BREAKING CHANGE:", "BREAKING-CHANGE:")


def validate_message(message: str) -> list[str]:
    """Return policy violations for one complete commit message."""
    normalized = message.rstrip("\r\n")
    lines = normalized.splitlines()
    if not lines or not lines[0].strip():
        return ["commit message must start with a non-empty header"]

    errors: list[str] = []
    header = lines[0]
    if len(header) > MAX_HEADER_LENGTH:
        errors.append(
            f"header is {len(header)} characters; maximum is {MAX_HEADER_LENGTH}"
        )
    if HEADER_PATTERN.fullmatch(header) is None:
        errors.append(
            "header must match "
            "<type>[optional scope][optional !]: <description> "
            f"using one of: {', '.join(ALLOWED_TYPES)}"
        )

    if len(lines) > 1 and lines[1] != "":
        errors.append("separate the header from the body with a blank line")

    for line in lines[2:]:
        if line.startswith(BREAKING_PREFIXES) and not line.partition(":")[2].strip():
            errors.append("a BREAKING CHANGE footer must include a description")

    return errors


def commits_in_range(revision_range: str) -> list[tuple[str, str]]:
    """Return non-merge commit hashes and messages from a Git revision range."""
    result = subprocess.run(
        [
            "git",
            "log",
            "--no-merges",
            "--format=%H%x00%B%x00",
            revision_range,
        ],
        check=True,
        capture_output=True,
        encoding="utf-8",
        text=True,
    )
    fields = result.stdout.split("\x00")
    if fields and not fields[-1].strip():
        fields.pop()
    if len(fields) % 2 != 0:
        raise RuntimeError("unexpected output from git log")

    commits: list[tuple[str, str]] = []
    for index in range(0, len(fields), 2):
        commit_hash = fields[index].strip()
        message = fields[index + 1].strip("\r\n")
        if commit_hash:
            commits.append((commit_hash, message))
    return commits


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Validate non-merge commits in a Git revision range."
    )
    parser.add_argument(
        "revision_range",
        help="Git revision range to inspect, for example origin/main..HEAD",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        commits = commits_in_range(args.revision_range)
    except (OSError, RuntimeError, subprocess.CalledProcessError) as error:
        print(f"Unable to read Git history: {error}", file=sys.stderr)
        return 2

    failures = 0
    for commit_hash, message in commits:
        errors = validate_message(message)
        if not errors:
            continue

        failures += 1
        header = message.splitlines()[0] if message.splitlines() else "<empty>"
        print(f"{commit_hash[:12]}: {header}", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)

    if failures:
        print(
            f"{failures} commit message(s) failed Conventional Commits validation.",
            file=sys.stderr,
        )
        return 1

    print(f"Validated {len(commits)} non-merge commit message(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
