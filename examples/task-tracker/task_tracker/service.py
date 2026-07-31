"""Application use cases for task management."""

from __future__ import annotations

from collections.abc import Callable
from datetime import UTC, datetime
from uuid import uuid4

from .domain import Task, TaskStatus
from .errors import TaskNotFoundError
from .repository import TaskRepository


def _current_time() -> datetime:
    return datetime.now(UTC)


def _new_identifier() -> str:
    return str(uuid4())


class TaskService:
    """Coordinate task use cases through an explicit repository boundary."""

    def __init__(
        self,
        repository: TaskRepository,
        *,
        clock: Callable[[], datetime] = _current_time,
        id_factory: Callable[[], str] = _new_identifier,
    ) -> None:
        self._repository = repository
        self._clock = clock
        self._id_factory = id_factory

    def add_task(self, title: str) -> Task:
        task = Task.create(
            task_id=self._id_factory(),
            title=title,
            created_at=self._clock(),
        )
        self._repository.add(task)
        return task

    def list_tasks(self, status: TaskStatus | None = None) -> list[Task]:
        tasks = self._repository.list_tasks()
        if status is not None:
            tasks = [task for task in tasks if task.status is status]
        return sorted(tasks, key=lambda task: (task.created_at, task.task_id))

    def complete_task(self, task_id: str) -> Task:
        task = next(
            (
                candidate
                for candidate in self._repository.list_tasks()
                if candidate.task_id == task_id
            ),
            None,
        )
        if task is None:
            raise TaskNotFoundError(task_id)

        completed_task = task.complete(self._clock())
        if completed_task is not task:
            self._repository.update(completed_task)
        return completed_task
