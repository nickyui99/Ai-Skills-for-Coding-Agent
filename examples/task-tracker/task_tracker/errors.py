"""Application errors with stable, user-facing meanings."""


class TaskTrackerError(Exception):
    """Base class for expected task-tracker failures."""


class ValidationError(TaskTrackerError):
    """Raised when input or stored data violates a domain invariant."""


class TaskNotFoundError(TaskTrackerError):
    """Raised when a requested task does not exist."""

    def __init__(self, task_id: str) -> None:
        super().__init__(f"Task '{task_id}' was not found.")
        self.task_id = task_id


class DuplicateTaskError(TaskTrackerError):
    """Raised when a repository already contains a task identifier."""

    def __init__(self, task_id: str) -> None:
        super().__init__(f"Task '{task_id}' already exists.")
        self.task_id = task_id


class DataStoreError(TaskTrackerError):
    """Raised when persisted task data cannot be read or written safely."""
