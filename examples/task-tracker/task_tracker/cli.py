"""Command-line delivery adapter."""

from __future__ import annotations

import argparse
import os
import sys
from collections.abc import Sequence
from pathlib import Path
from typing import TextIO

from .domain import TaskStatus
from .errors import TaskTrackerError
from .repository import JsonTaskRepository
from .service import TaskService


def _default_data_file() -> Path:
    configured_path = os.environ.get("TASK_TRACKER_FILE")
    if configured_path:
        return Path(configured_path)
    return Path.home() / ".task-tracker" / "tasks.json"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="task-tracker",
        description="Track small tasks in a local JSON file.",
    )
    parser.add_argument(
        "--data-file",
        type=Path,
        default=_default_data_file(),
        help="JSON storage path (default: TASK_TRACKER_FILE or user home).",
    )

    commands = parser.add_subparsers(dest="command", required=True)

    add_parser = commands.add_parser("add", help="Add a pending task.")
    add_parser.add_argument("title", help="Task title.")

    list_parser = commands.add_parser("list", help="List stored tasks.")
    list_parser.add_argument(
        "--status",
        choices=["all", *[status.value for status in TaskStatus]],
        default="all",
        help="Filter by lifecycle status.",
    )

    complete_parser = commands.add_parser("complete", help="Complete a task.")
    complete_parser.add_argument("task_id", help="Identifier returned by add.")

    return parser


def run(
    argv: Sequence[str] | None = None,
    *,
    stdout: TextIO = sys.stdout,
    stderr: TextIO = sys.stderr,
) -> int:
    arguments = build_parser().parse_args(argv)
    service = TaskService(JsonTaskRepository(arguments.data_file))

    try:
        if arguments.command == "add":
            task = service.add_task(arguments.title)
            print(f"Added {task.task_id}: {task.title}", file=stdout)
            return 0

        if arguments.command == "list":
            status = None if arguments.status == "all" else TaskStatus(arguments.status)
            tasks = service.list_tasks(status)
            if not tasks:
                print("No tasks found.", file=stdout)
                return 0
            for task in tasks:
                marker = "x" if task.status is TaskStatus.COMPLETED else " "
                print(f"[{marker}] {task.task_id}  {task.title}", file=stdout)
            return 0

        task = service.complete_task(arguments.task_id)
        print(f"Completed {task.task_id}: {task.title}", file=stdout)
        return 0
    except TaskTrackerError as error:
        print(f"Error: {error}", file=stderr)
        return 1


def main() -> None:
    raise SystemExit(run())
