"""Unit tests for Task model."""

from datetime import datetime

import pytest

from src.models.task import Task, TaskStatus


def test_task_creation():
    """Test creating a Task with all fields."""
    created = datetime.now()
    task = Task(
        id=1, description="Buy groceries", status=TaskStatus.PENDING, created_at=created
    )

    assert task.id == 1
    assert task.description == "Buy groceries"
    assert task.status == TaskStatus.PENDING
    assert task.created_at == created


def test_task_status_enum():
    """Test TaskStatus enum values."""
    assert TaskStatus.PENDING.value == "pending"
    assert TaskStatus.COMPLETE.value == "complete"


def test_task_string_representation_pending():
    """Test string representation of pending task."""
    task = Task(id=1, description="Test task", status=TaskStatus.PENDING, created_at=datetime.now())
    assert "1. Test task" in str(task)
    assert "[ ]" in str(task)


def test_task_string_representation_complete():
    """Test string representation of completed task."""
    task = Task(
        id=2, description="Done task", status=TaskStatus.COMPLETE, created_at=datetime.now()
    )
    assert "2. Done task" in str(task)
    assert "[X]" in str(task)
