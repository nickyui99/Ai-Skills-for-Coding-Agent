from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from task_tracker.cli import run


class TaskTrackerCliTests(TestCase):
    def setUp(self) -> None:
        self.temporary_directory = TemporaryDirectory()
        self.addCleanup(self.temporary_directory.cleanup)
        self.data_file = Path(self.temporary_directory.name) / "tasks.json"

    def invoke(self, *arguments: str) -> tuple[int, str, str]:
        stdout = StringIO()
        stderr = StringIO()
        exit_code = run(
            ["--data-file", str(self.data_file), *arguments],
            stdout=stdout,
            stderr=stderr,
        )
        return exit_code, stdout.getvalue(), stderr.getvalue()

    def test_add_list_complete_journey(self) -> None:
        add_exit, add_output, add_error = self.invoke("add", "Build a useful example")
        task_id = add_output.removeprefix("Added ").split(":", maxsplit=1)[0]

        list_exit, pending_output, list_error = self.invoke(
            "list", "--status", "pending"
        )
        complete_exit, complete_output, complete_error = self.invoke(
            "complete", task_id
        )
        _, completed_output, _ = self.invoke("list", "--status", "completed")

        self.assertEqual(0, add_exit)
        self.assertEqual("", add_error)
        self.assertEqual(0, list_exit)
        self.assertEqual("", list_error)
        self.assertIn(f"[ ] {task_id}  Build a useful example", pending_output)
        self.assertEqual(0, complete_exit)
        self.assertEqual("", complete_error)
        self.assertEqual(
            f"Completed {task_id}: Build a useful example\n",
            complete_output,
        )
        self.assertIn(f"[x] {task_id}  Build a useful example", completed_output)

    def test_blank_title_returns_expected_error(self) -> None:
        exit_code, output, error = self.invoke("add", "   ")

        self.assertEqual(1, exit_code)
        self.assertEqual("", output)
        self.assertEqual("Error: Task title cannot be empty.\n", error)

    def test_complete_missing_task_returns_expected_error(self) -> None:
        exit_code, output, error = self.invoke("complete", "missing")

        self.assertEqual(1, exit_code)
        self.assertEqual("", output)
        self.assertEqual("Error: Task 'missing' was not found.\n", error)

    def test_empty_list_has_stable_message(self) -> None:
        exit_code, output, error = self.invoke("list")

        self.assertEqual(0, exit_code)
        self.assertEqual("No tasks found.\n", output)
        self.assertEqual("", error)
