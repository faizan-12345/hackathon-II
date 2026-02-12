"""Abstract storage interface for task persistence."""

from abc import ABC, abstractmethod
from typing import Optional

from src.models.task import Task


class StorageBase(ABC):
    """
    Abstract base class defining the storage interface.

    All storage implementations (in-memory, database, etc.) must implement
    these methods to ensure compatibility with the service layer.
    """

    @abstractmethod
    def add(self, task: Task) -> int:
        """
        Add a new task to storage.

        Args:
            task: Task object to store (ID will be assigned)

        Returns:
            The assigned task ID
        """
        pass

    @abstractmethod
    def get(self, id: int) -> Optional[Task]:
        """
        Retrieve a task by ID.

        Args:
            id: Task identifier

        Returns:
            Task object if found, None otherwise
        """
        pass

    @abstractmethod
    def get_all(self) -> list[Task]:
        """
        Retrieve all tasks.

        Returns:
            List of all tasks (may be empty)
        """
        pass

    @abstractmethod
    def update(self, id: int, task: Task) -> bool:
        """
        Update an existing task.

        Args:
            id: Task identifier
            task: Updated task object

        Returns:
            True if task was found and updated, False otherwise
        """
        pass

    @abstractmethod
    def delete(self, id: int) -> bool:
        """
        Delete a task.

        Args:
            id: Task identifier

        Returns:
            True if task was found and deleted, False otherwise
        """
        pass

    @abstractmethod
    def exists(self, id: int) -> bool:
        """
        Check if a task ID exists.

        Args:
            id: Task identifier

        Returns:
            True if task exists, False otherwise
        """
        pass
