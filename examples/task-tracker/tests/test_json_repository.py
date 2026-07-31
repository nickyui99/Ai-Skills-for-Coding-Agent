import json
from datetime import UTC, datetime, timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from task_tracker.domain import Task, TaskStatus
from task_tracker.errors import DataStoreError, DuplicateTaskError, TaskNotFoundError
from task_tracker.repository import JsonTaskRepository


class JsonTaskRepositoryTests(TestCase):
    def setUp(self) -> None:
        self.temporary_directory = TemporaryDirectory()
        self.addCleanup(self.temporary_directory.cleanup)
        self.data_file = Path(self.temporary_directory.name) / "tasks.json"
        self.repository = JsonTaskRepository(self.data_file)
        self.created_at = datetime(2026, 7, 31, 9, 0, tzinfo=UTC)

    def test_missing_file_represents_empty_repository(self) -> None:
        self.assertEqual([], self.repository.list_tasks())

    def test_add_and_update_round_trip_through_json(self) -> None:
        task = Task.create("task-1", "Persist safely", self.created_at)
        self.repository.add(task)

        completed_task = task.complete(self.created_at + timedelta(minutes=1))
        self.repository.update(completed_task)

        reloaded_tasks = self.repository.list_tasks()
        self.assertEqual([completed_task], reloaded_tasks)
        self.assertEqual(TaskStatus.COMPLETED, reloaded_tasks[0].status)
        self.assertTrue(self.data_file.read_text(encoding="utf-8").endswith("\n"))

    def test_add_rejects_duplicate_identifier(self) -> None:
        task = Task.create("task-1", "Unique identifier", self.created_at)
        self.repository.add(task)

        with self.assertRaisesRegex(DuplicateTaskError, "already exists"):
            self.repository.add(task)

    def test_update_rejects_missing_identifier(self) -> None:
        task = Task.create("missing", "Missing", self.created_at)

        with self.assertRaisesRegex(TaskNotFoundError, "was not found"):
            self.repository.update(task)

    def test_corrupt_json_reports_data_store_error(self) -> None:
        self.data_file.write_text("{not-json", encoding="utf-8")

        with self.assertRaisesRegex(DataStoreError, "Could not read"):
            self.repository.list_tasks()

    def test_duplicate_identifier_in_stored_data_is_rejected(self) -> None:
        task = Task.create("task-1", "Duplicated", self.created_at)
        self.data_file.write_text(
            json.dumps([task.to_dict(), task.to_dict()]),
            encoding="utf-8",
        )

        with self.assertRaisesRegex(DataStoreError, "duplicate identifier"):
            self.repository.list_tasks()

    def test_invalid_stored_task_is_rejected(self) -> None:
        self.data_file.write_text(
            json.dumps([{"task_id": "incomplete"}]),
            encoding="utf-8",
        )

        with self.assertRaisesRegex(DataStoreError, "invalid task"):
            self.repository.list_tasks()
