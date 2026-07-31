from datetime import UTC, datetime, timedelta
from unittest import TestCase

from task_tracker.domain import Task, TaskStatus
from task_tracker.errors import DuplicateTaskError, TaskNotFoundError
from task_tracker.service import TaskService


class InMemoryTaskRepository:
    def __init__(self, tasks: list[Task] | None = None) -> None:
        self.tasks_by_id = {
            task.task_id: task for task in (tasks if tasks is not None else [])
        }
        self.update_count = 0

    def list_tasks(self) -> list[Task]:
        return list(self.tasks_by_id.values())

    def add(self, task: Task) -> None:
        if task.task_id in self.tasks_by_id:
            raise DuplicateTaskError(task.task_id)
        self.tasks_by_id[task.task_id] = task

    def update(self, task: Task) -> None:
        if task.task_id not in self.tasks_by_id:
            raise TaskNotFoundError(task.task_id)
        self.update_count += 1
        self.tasks_by_id[task.task_id] = task


class TaskServiceTests(TestCase):
    def setUp(self) -> None:
        self.created_at = datetime(2026, 7, 31, 9, 0, tzinfo=UTC)

    def test_add_task_uses_injected_identifier_and_clock(self) -> None:
        repository = InMemoryTaskRepository()
        service = TaskService(
            repository,
            clock=lambda: self.created_at,
            id_factory=lambda: "task-1",
        )

        task = service.add_task("Write service test")

        self.assertEqual("task-1", task.task_id)
        self.assertEqual(self.created_at, task.created_at)
        self.assertEqual([task], repository.list_tasks())

    def test_list_tasks_filters_status_and_sorts_oldest_first(self) -> None:
        newer_pending = Task.create(
            "task-2",
            "Newer",
            self.created_at + timedelta(minutes=1),
        )
        older_pending = Task.create("task-1", "Older", self.created_at)
        completed = Task.create(
            "task-3",
            "Completed",
            self.created_at + timedelta(minutes=2),
        ).complete(self.created_at + timedelta(minutes=3))
        service = TaskService(
            InMemoryTaskRepository([newer_pending, completed, older_pending])
        )

        tasks = service.list_tasks(TaskStatus.PENDING)

        self.assertEqual([older_pending, newer_pending], tasks)

    def test_complete_task_updates_repository(self) -> None:
        task = Task.create("task-1", "Finish me", self.created_at)
        completed_at = self.created_at + timedelta(minutes=5)
        repository = InMemoryTaskRepository([task])
        service = TaskService(repository, clock=lambda: completed_at)

        completed_task = service.complete_task("task-1")

        self.assertEqual(TaskStatus.COMPLETED, completed_task.status)
        self.assertEqual(completed_at, completed_task.completed_at)
        self.assertEqual(completed_task, repository.tasks_by_id["task-1"])

    def test_complete_task_is_idempotent_without_rewriting_repository(self) -> None:
        completed_task = Task.create(
            "task-1", "Already complete", self.created_at
        ).complete(self.created_at + timedelta(minutes=1))
        repository = InMemoryTaskRepository([completed_task])
        service = TaskService(
            repository,
            clock=lambda: self.created_at + timedelta(minutes=2),
        )

        result = service.complete_task("task-1")

        self.assertIs(completed_task, result)
        self.assertEqual(completed_task, repository.tasks_by_id["task-1"])
        self.assertEqual(0, repository.update_count)

    def test_complete_missing_task_reports_stable_error(self) -> None:
        service = TaskService(InMemoryTaskRepository())

        with self.assertRaisesRegex(TaskNotFoundError, "missing"):
            service.complete_task("missing")
