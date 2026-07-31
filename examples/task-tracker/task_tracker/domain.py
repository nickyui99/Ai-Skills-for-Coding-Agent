"""Task domain model and invariants."""

from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import datetime
from enum import StrEnum
from typing import Any

from .errors import ValidationError

MAXIMUM_TITLE_LENGTH = 200


class TaskStatus(StrEnum):
    """Observable lifecycle states for a task."""

    PENDING = "pending"
    COMPLETED = "completed"


def normalize_title(title: str) -> str:
    """Normalize and validate a user-provided task title."""

    if not isinstance(title, str):
        raise ValidationError("Task title must be text.")

    normalized_title = " ".join(title.split())
    if not normalized_title:
        raise ValidationError("Task title cannot be empty.")
    if len(normalized_title) > MAXIMUM_TITLE_LENGTH:
        raise ValidationError(
            f"Task title cannot exceed {MAXIMUM_TITLE_LENGTH} characters."
        )
    return normalized_title


def _require_timezone_aware(value: datetime, field_name: str) -> None:
    if not isinstance(value, datetime):
        raise ValidationError(f"{field_name} must be a datetime.")
    if value.tzinfo is None or value.utcoffset() is None:
        raise ValidationError(f"{field_name} must include a timezone.")


@dataclass(frozen=True, slots=True)
class Task:
    """An immutable task that preserves valid lifecycle state."""

    task_id: str
    title: str
    status: TaskStatus
    created_at: datetime
    completed_at: datetime | None = None

    def __post_init__(self) -> None:
        if not isinstance(self.task_id, str) or not self.task_id.strip():
            raise ValidationError("Task identifier cannot be empty.")

        object.__setattr__(self, "task_id", self.task_id.strip())
        object.__setattr__(self, "title", normalize_title(self.title))
        if not isinstance(self.status, TaskStatus):
            raise ValidationError("Task status is invalid.")
        _require_timezone_aware(self.created_at, "created_at")

        if self.status is TaskStatus.PENDING and self.completed_at is not None:
            raise ValidationError("A pending task cannot have a completion time.")
        if self.status is TaskStatus.COMPLETED and self.completed_at is None:
            raise ValidationError("A completed task requires a completion time.")
        if self.completed_at is not None:
            _require_timezone_aware(self.completed_at, "completed_at")
            if self.completed_at < self.created_at:
                raise ValidationError(
                    "Task completion time cannot precede its creation time."
                )

    @classmethod
    def create(cls, task_id: str, title: str, created_at: datetime) -> Task:
        """Create a pending task from validated input."""

        return cls(
            task_id=task_id,
            title=title,
            status=TaskStatus.PENDING,
            created_at=created_at,
        )

    def complete(self, completed_at: datetime) -> Task:
        """Return the completed task, preserving idempotency."""

        if self.status is TaskStatus.COMPLETED:
            return self
        return replace(
            self,
            status=TaskStatus.COMPLETED,
            completed_at=completed_at,
        )

    def to_dict(self) -> dict[str, str | None]:
        """Serialize the stable persistence contract."""

        return {
            "task_id": self.task_id,
            "title": self.title,
            "status": self.status.value,
            "created_at": self.created_at.isoformat(),
            "completed_at": (
                self.completed_at.isoformat() if self.completed_at is not None else None
            ),
        }

    @classmethod
    def from_dict(cls, value: Any) -> Task:
        """Deserialize persisted data while reapplying domain validation."""

        if not isinstance(value, dict):
            raise ValidationError("Stored task must be a JSON object.")

        try:
            completed_at_text = value["completed_at"]
            completed_at = (
                datetime.fromisoformat(completed_at_text)
                if completed_at_text is not None
                else None
            )
            return cls(
                task_id=value["task_id"],
                title=value["title"],
                status=TaskStatus(value["status"]),
                created_at=datetime.fromisoformat(value["created_at"]),
                completed_at=completed_at,
            )
        except (KeyError, TypeError, ValueError) as error:
            raise ValidationError("Stored task has an invalid schema.") from error
