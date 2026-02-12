"""Task service layer implementing business logic."""

from datetime import datetime
from typing import NamedTuple, Optional

from src.models.task import Task, TaskStatus
from src.storage.base import StorageBase


class ServiceResult(NamedTuple):
    """
    Result wrapper for service operations.

    Attributes:
        success: True if operation succeeded
        message: Human-readable result message
        data: Optional result data (task, ID, list, etc.)
    """

    success: bool
    message: str
    data: Optional[object] = None


class TaskService:
    """
    Service layer for task operations.

    Implements business logic and validation, delegating storage operations
    to the injected storage implementation.
    """

    def __init__(self, storage: StorageBase) -> None:
        """
        Initialize service with storage backend.

        Args:
            storage: Storage implementation (memory, database, etc.)
        """
        self._storage = storage

    def add_task(self, description: str) -> ServiceResult:
        """
        Add a new task with validation.

        Args:
            description: Task description text

        Returns:
            ServiceResult with assigned task ID on success
        """
        # Validate description
        description = description.strip()
        if not description:
            return ServiceResult(False, "Task description cannot be empty", None)
        if len(description) > 500:
            return ServiceResult(False, "Task description cannot exceed 500 characters", None)

        # Create task with PENDING status
        task = Task(
            id=0,  # Will be assigned by storage
            description=description,
            status=TaskStatus.PENDING,
            created_at=datetime.now(),
        )

        # Store and return result
        task_id = self._storage.add(task)
        return ServiceResult(True, f"Task {task_id} added successfully", task_id)

    def get_task(self, id: int) -> ServiceResult:
        """
        Retrieve a task by ID.

        Args:
            id: Task identifier

        Returns:
            ServiceResult with task object on success
        """
        if id <= 0:
            return ServiceResult(False, "Invalid task ID", None)

        task = self._storage.get(id)
        if task is None:
            return ServiceResult(False, f"Task {id} not found", None)

        return ServiceResult(True, f"Task {id} retrieved", task)

    def list_tasks(self) -> ServiceResult:
        """
        Retrieve all tasks.

        Returns:
            ServiceResult with list of all tasks (may be empty)
        """
        tasks = self._storage.get_all()
        count = len(tasks)
        message = f"Found {count} task{'s' if count != 1 else ''}"
        return ServiceResult(True, message, tasks)

    def update_task(self, id: int, description: str) -> ServiceResult:
        """
        Update a task's description.

        Args:
            id: Task identifier
            description: New description text

        Returns:
            ServiceResult indicating success or failure
        """
        # Validate description
        description = description.strip()
        if not description:
            return ServiceResult(False, "Task description cannot be empty", None)
        if len(description) > 500:
            return ServiceResult(False, "Task description cannot exceed 500 characters", None)

        # Get existing task
        task = self._storage.get(id)
        if task is None:
            return ServiceResult(False, f"Task {id} not found", None)

        # Update task
        task.description = description
        self._storage.update(id, task)
        return ServiceResult(True, f"Task {id} updated successfully", None)

    def delete_task(self, id: int) -> ServiceResult:
        """
        Delete a task.

        Args:
            id: Task identifier

        Returns:
            ServiceResult indicating success or failure
        """
        if not self._storage.exists(id):
            return ServiceResult(False, f"Task {id} not found", None)

        self._storage.delete(id)
        return ServiceResult(True, f"Task {id} deleted successfully", None)

    def complete_task(self, id: int) -> ServiceResult:
        """
        Mark a task as complete.

        Args:
            id: Task identifier

        Returns:
            ServiceResult indicating success or failure
        """
        task = self._storage.get(id)
        if task is None:
            return ServiceResult(False, f"Task {id} not found", None)

        if task.status == TaskStatus.COMPLETE:
            return ServiceResult(True, f"Task {id} is already complete", None)

        task.status = TaskStatus.COMPLETE
        self._storage.update(id, task)
        return ServiceResult(True, f"Task {id} marked as complete", None)
