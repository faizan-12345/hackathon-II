"""Task model and status enum."""

from dataclasses import dataclass
from datetime import datetime
from enum import Enum


class TaskStatus(Enum):
    """Task completion status."""

    PENDING = "pending"
    COMPLETE = "complete"


@dataclass
class Task:
    """
    Represents a single todo item.

    Attributes:
        id: Unique identifier (assigned by storage)
        description: Text describing what needs to be done (1-500 chars)
        status: Current completion state (PENDING or COMPLETE)
        created_at: Timestamp when task was added
    """

    id: int
    description: str
    status: TaskStatus
    created_at: datetime

    def __str__(self) -> str:
        """Return human-readable string representation."""
        status_str = "X" if self.status == TaskStatus.COMPLETE else " "
        return f"[{status_str}] {self.id}. {self.description}"
