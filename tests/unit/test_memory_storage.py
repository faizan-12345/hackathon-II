"""Unit tests for MemoryStorage."""

from datetime import datetime

import pytest

from src.models.task import Task, TaskStatus
from src.storage.memory import MemoryStorage


def test_add_task(storage):
    """Test adding a task assigns unique ID."""
    task = Task(id=0, description="Test task", status=TaskStatus.PENDING, created_at=datetime.now())
    task_id = storage.add(task)

    assert task_id == 1
    assert task.id == 1


def test_add_multiple_tasks(storage):
    """Test adding multiple tasks assigns sequential IDs."""
    task1 = Task(id=0, description="Task 1", status=TaskStatus.PENDING, created_at=datetime.now())
    task2 = Task(id=0, description="Task 2", status=TaskStatus.PENDING, created_at=datetime.now())

    id1 = storage.add(task1)
    id2 = storage.add(task2)

    assert id1 == 1
    assert id2 == 2


def test_get_existing_task(storage):
    """Test retrieving an existing task."""
    task = Task(id=0, description="Test task", status=TaskStatus.PENDING, created_at=datetime.now())
    task_id = storage.add(task)

    retrieved = storage.get(task_id)
    assert retrieved is not None
    assert retrieved.description == "Test task"


def test_get_nonexistent_task(storage):
    """Test retrieving a non-existent task returns None."""
    result = storage.get(999)
    assert result is None


def test_get_all_empty(storage):
    """Test get_all returns empty list when no tasks exist."""
    tasks = storage.get_all()
    assert tasks == []


def test_get_all_with_tasks(storage):
    """Test get_all returns all added tasks."""
    task1 = Task(id=0, description="Task 1", status=TaskStatus.PENDING, created_at=datetime.now())
    task2 = Task(id=0, description="Task 2", status=TaskStatus.PENDING, created_at=datetime.now())

    storage.add(task1)
    storage.add(task2)

    tasks = storage.get_all()
    assert len(tasks) == 2
    assert tasks[0].description == "Task 1"
    assert tasks[1].description == "Task 2"


def test_update_existing_task(storage):
    """Test updating an existing task."""
    task = Task(id=0, description="Original", status=TaskStatus.PENDING, created_at=datetime.now())
    task_id = storage.add(task)

    task.description = "Updated"
    result = storage.update(task_id, task)

    assert result is True
    retrieved = storage.get(task_id)
    assert retrieved.description == "Updated"


def test_update_nonexistent_task(storage):
    """Test updating a non-existent task returns False."""
    task = Task(id=999, description="Test", status=TaskStatus.PENDING, created_at=datetime.now())
    result = storage.update(999, task)
    assert result is False


def test_delete_existing_task(storage):
    """Test deleting an existing task."""
    task = Task(id=0, description="Test task", status=TaskStatus.PENDING, created_at=datetime.now())
    task_id = storage.add(task)

    result = storage.delete(task_id)
    assert result is True
    assert storage.get(task_id) is None


def test_delete_nonexistent_task(storage):
    """Test deleting a non-existent task returns False."""
    result = storage.delete(999)
    assert result is False


def test_id_not_reused_after_delete(storage):
    """Test that deleted task IDs are not reused."""
    task1 = Task(id=0, description="Task 1", status=TaskStatus.PENDING, created_at=datetime.now())
    task2 = Task(id=0, description="Task 2", status=TaskStatus.PENDING, created_at=datetime.now())

    id1 = storage.add(task1)
    storage.delete(id1)
    id2 = storage.add(task2)

    assert id2 != id1
    assert id2 == 2  # ID counter continues


def test_exists_returns_true_for_existing_task(storage):
    """Test exists returns True for existing task."""
    task = Task(id=0, description="Test task", status=TaskStatus.PENDING, created_at=datetime.now())
    task_id = storage.add(task)

    assert storage.exists(task_id) is True


def test_exists_returns_false_for_nonexistent_task(storage):
    """Test exists returns False for non-existent task."""
    assert storage.exists(999) is False
