"""In-memory storage implementation using dictionary."""

from typing import Optional

from src.models.task import Task
from src.storage.base import StorageBase


class MemoryStorage(StorageBase):
    """
    In-memory storage implementation using a Python dictionary.

    Tasks are stored in a dict keyed by task ID. IDs are auto-incremented
    and never reused after deletion.
    """

    def __init__(self) -> None:
        """Initialize empty storage with ID counter starting at 1."""
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add(self, task: Task) -> int:
        """
        Add a new task to storage and assign a unique ID.

        Args:
            task: Task object to store (ID will be overwritten)

        Returns:
            The assigned task ID
        """
        task_id = self._next_id
        task.id = task_id
        self._tasks[task_id] = task
        self._next_id += 1
        return task_id

    def get(self, id: int) -> Optional[Task]:
        """
        Retrieve a task by ID.

        Args:
            id: Task identifier

        Returns:
            Task object if found, None otherwise
        """
        return self._tasks.get(id)

    def get_all(self) -> list[Task]:
        """
        Retrieve all tasks.

        Returns:
            List of all tasks in insertion order (may be empty)
        """
        return list(self._tasks.values())

    def update(self, id: int, task: Task) -> bool:
        """
        Update an existing task.

        Args:
            id: Task identifier
            task: Updated task object

        Returns:
            True if task was found and updated, False otherwise
        """
        if id not in self._tasks:
            return False
        self._tasks[id] = task
        return True

    def delete(self, id: int) -> bool:
        """
        Delete a task. ID is not reused.

        Args:
            id: Task identifier

        Returns:
            True if task was found and deleted, False otherwise
        """
        if id not in self._tasks:
            return False
        del self._tasks[id]
        return True

    def exists(self, id: int) -> bool:
        """
        Check if a task ID exists.

        Args:
            id: Task identifier

        Returns:
            True if task exists, False otherwise
        """
        return id in self._tasks
