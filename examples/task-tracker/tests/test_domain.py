from datetime import UTC, datetime, timedelta
from unittest import TestCase

from task_tracker.domain import MAXIMUM_TITLE_LENGTH, Task, TaskStatus
from task_tracker.errors import ValidationError


class TaskDomainTests(TestCase):
    def setUp(self) -> None:
        self.created_at = datetime(2026, 7, 31, 9, 0, tzinfo=UTC)

    def test_create_normalizes_title_and_starts_pending(self) -> None:
        task = Task.create("task-1", "  Write   useful tests  ", self.created_at)

        self.assertEqual("Write useful tests", task.title)
        self.assertEqual(TaskStatus.PENDING, task.status)
        self.assertIsNone(task.completed_at)

    def test_create_rejects_blank_title(self) -> None:
        with self.assertRaisesRegex(ValidationError, "cannot be empty"):
            Task.create("task-1", "   ", self.created_at)

    def test_create_rejects_overlong_title(self) -> None:
        with self.assertRaisesRegex(ValidationError, "cannot exceed"):
            Task.create(
                "task-1",
                "x" * (MAXIMUM_TITLE_LENGTH + 1),
                self.created_at,
            )

    def test_direct_construction_rejects_invalid_status_type(self) -> None:
        with self.assertRaisesRegex(ValidationError, "status is invalid"):
            Task(
                task_id="task-1",
                title="Invalid state",
                status="pending",  # type: ignore[arg-type]
                created_at=self.created_at,
            )

    def test_create_rejects_non_datetime_creation_time(self) -> None:
        with self.assertRaisesRegex(ValidationError, "must be a datetime"):
            Task.create(
                "task-1",
                "Invalid time",
                "2026-07-31T09:00:00Z",  # type: ignore[arg-type]
            )

    def test_complete_is_idempotent_and_preserves_first_completion_time(self) -> None:
        task = Task.create("task-1", "Ship safely", self.created_at)
        first_completion = self.created_at + timedelta(minutes=5)

        completed_task = task.complete(first_completion)
        repeated_completion = completed_task.complete(
            self.created_at + timedelta(minutes=10)
        )

        self.assertEqual(TaskStatus.COMPLETED, completed_task.status)
        self.assertEqual(first_completion, completed_task.completed_at)
        self.assertIs(completed_task, repeated_completion)

    def test_complete_rejects_time_before_creation(self) -> None:
        task = Task.create("task-1", "Respect time", self.created_at)

        with self.assertRaisesRegex(ValidationError, "cannot precede"):
            task.complete(self.created_at - timedelta(seconds=1))

    def test_serialization_round_trip_preserves_task(self) -> None:
        task = Task.create("task-1", "Persist me", self.created_at).complete(
            self.created_at + timedelta(minutes=1)
        )

        self.assertEqual(task, Task.from_dict(task.to_dict()))

    def test_deserialization_rejects_invalid_completed_state(self) -> None:
        raw_task = {
            "task_id": "task-1",
            "title": "Broken state",
            "status": "completed",
            "created_at": self.created_at.isoformat(),
            "completed_at": None,
        }

        with self.assertRaisesRegex(ValidationError, "requires a completion"):
            Task.from_dict(raw_task)
