"""Persistence boundary and JSON implementation."""

from __future__ import annotations

import json
import os
import tempfile
from collections.abc import Iterable
from pathlib import Path
from typing import Protocol

from .domain import Task
from .errors import (
    DataStoreError,
    DuplicateTaskError,
    TaskNotFoundError,
    ValidationError,
)


class TaskRepository(Protocol):
    """Persistence operations required by task use cases."""

    def list_tasks(self) -> list[Task]:
        """Return all stored tasks."""

    def add(self, task: Task) -> None:
        """Persist a new task."""

    def update(self, task: Task) -> None:
        """Replace an existing task."""


class JsonTaskRepository:
    """Persist tasks to one JSON file using atomic replacement."""

    def __init__(self, data_file: Path) -> None:
        self._data_file = data_file

    def list_tasks(self) -> list[Task]:
        return list(self._load_by_id().values())

    def add(self, task: Task) -> None:
        tasks_by_id = self._load_by_id()
        if task.task_id in tasks_by_id:
            raise DuplicateTaskError(task.task_id)
        tasks_by_id[task.task_id] = task
        self._save(tasks_by_id.values())

    def update(self, task: Task) -> None:
        tasks_by_id = self._load_by_id()
        if task.task_id not in tasks_by_id:
            raise TaskNotFoundError(task.task_id)
        tasks_by_id[task.task_id] = task
        self._save(tasks_by_id.values())

    def _load_by_id(self) -> dict[str, Task]:
        if not self._data_file.exists():
            return {}

        try:
            raw_tasks = json.loads(self._data_file.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            raise DataStoreError(
                f"Could not read task data from '{self._data_file}'."
            ) from error

        if not isinstance(raw_tasks, list):
            raise DataStoreError("Task data must contain a JSON array.")

        tasks_by_id: dict[str, Task] = {}
        try:
            for raw_task in raw_tasks:
                task = Task.from_dict(raw_task)
                if task.task_id in tasks_by_id:
                    raise DataStoreError(
                        f"Task data contains duplicate identifier '{task.task_id}'."
                    )
                tasks_by_id[task.task_id] = task
        except ValidationError as error:
            raise DataStoreError("Task data contains an invalid task.") from error
        return tasks_by_id

    def _save(self, tasks: Iterable[Task]) -> None:
        parent_directory = self._data_file.parent
        temporary_path: Path | None = None

        try:
            parent_directory.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                dir=parent_directory,
                prefix=f".{self._data_file.name}.",
                suffix=".tmp",
                delete=False,
            ) as temporary_file:
                temporary_path = Path(temporary_file.name)
                json.dump(
                    [task.to_dict() for task in tasks],
                    temporary_file,
                    indent=2,
                    sort_keys=True,
                )
                temporary_file.write("\n")
                temporary_file.flush()
                os.fsync(temporary_file.fileno())

            os.replace(temporary_path, self._data_file)
        except OSError as error:
            if temporary_path is not None:
                temporary_path.unlink(missing_ok=True)
            raise DataStoreError(
                f"Could not safely write task data to '{self._data_file}'."
            ) from error
