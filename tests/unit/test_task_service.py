"""Unit tests for TaskService."""

from datetime import datetime

import pytest

from src.models.task import TaskStatus
from src.services.task_service import TaskService


def test_add_task_success(service):
    """Test adding a valid task."""
    result = service.add_task("Buy groceries")

    assert result.success is True
    assert "added successfully" in result.message
    assert result.data == 1


def test_add_task_empty_description(service):
    """Test adding task with empty description fails."""
    result = service.add_task("")

    assert result.success is False
    assert "cannot be empty" in result.message
    assert result.data is None


def test_add_task_whitespace_only(service):
    """Test adding task with whitespace-only description fails."""
    result = service.add_task("   ")

    assert result.success is False
    assert "cannot be empty" in result.message


def test_add_task_too_long(service):
    """Test adding task with description exceeding 500 chars fails."""
    long_description = "x" * 501
    result = service.add_task(long_description)

    assert result.success is False
    assert "cannot exceed 500 characters" in result.message


def test_add_task_exactly_500_chars(service):
    """Test adding task with exactly 500 chars succeeds."""
    description = "x" * 500
    result = service.add_task(description)

    assert result.success is True


def test_add_multiple_tasks(service):
    """Test adding multiple tasks assigns different IDs."""
    result1 = service.add_task("Task 1")
    result2 = service.add_task("Task 2")

    assert result1.data == 1
    assert result2.data == 2


def test_list_tasks_empty(service):
    """Test listing tasks when none exist."""
    result = service.list_tasks()

    assert result.success is True
    assert result.data == []
    assert "0 tasks" in result.message


def test_list_tasks_with_data(service):
    """Test listing tasks returns all added tasks."""
    service.add_task("Task 1")
    service.add_task("Task 2")

    result = service.list_tasks()

    assert result.success is True
    assert len(result.data) == 2
    assert "2 tasks" in result.message


def test_get_task_success(service):
    """Test retrieving an existing task."""
    add_result = service.add_task("Test task")
    task_id = add_result.data

    result = service.get_task(task_id)

    assert result.success is True
    assert result.data.description == "Test task"


def test_get_task_not_found(service):
    """Test retrieving non-existent task."""
    result = service.get_task(999)

    assert result.success is False
    assert "not found" in result.message


def test_get_task_invalid_id(service):
    """Test retrieving task with invalid ID."""
    result = service.get_task(0)

    assert result.success is False
    assert "Invalid task ID" in result.message


def test_update_task_success(service):
    """Test updating a task's description."""
    add_result = service.add_task("Original description")
    task_id = add_result.data

    result = service.update_task(task_id, "Updated description")

    assert result.success is True
    assert "updated successfully" in result.message

    # Verify update
    get_result = service.get_task(task_id)
    assert get_result.data.description == "Updated description"


def test_update_task_not_found(service):
    """Test updating non-existent task."""
    result = service.update_task(999, "New description")

    assert result.success is False
    assert "not found" in result.message


def test_update_task_empty_description(service):
    """Test updating task with empty description fails."""
    add_result = service.add_task("Original")
    task_id = add_result.data

    result = service.update_task(task_id, "")

    assert result.success is False
    assert "cannot be empty" in result.message


def test_update_task_too_long(service):
    """Test updating task with description exceeding 500 chars fails."""
    add_result = service.add_task("Original")
    task_id = add_result.data

    result = service.update_task(task_id, "x" * 501)

    assert result.success is False
    assert "cannot exceed 500 characters" in result.message


def test_delete_task_success(service):
    """Test deleting an existing task."""
    add_result = service.add_task("Test task")
    task_id = add_result.data

    result = service.delete_task(task_id)

    assert result.success is True
    assert "deleted successfully" in result.message

    # Verify deletion
    get_result = service.get_task(task_id)
    assert get_result.success is False


def test_delete_task_not_found(service):
    """Test deleting non-existent task."""
    result = service.delete_task(999)

    assert result.success is False
    assert "not found" in result.message


def test_complete_task_success(service):
    """Test marking a task as complete."""
    add_result = service.add_task("Test task")
    task_id = add_result.data

    result = service.complete_task(task_id)

    assert result.success is True
    assert "marked as complete" in result.message

    # Verify completion
    get_result = service.get_task(task_id)
    assert get_result.data.status == TaskStatus.COMPLETE


def test_complete_task_not_found(service):
    """Test completing non-existent task."""
    result = service.complete_task(999)

    assert result.success is False
    assert "not found" in result.message


def test_complete_task_already_complete(service):
    """Test completing an already completed task."""
    add_result = service.add_task("Test task")
    task_id = add_result.data

    service.complete_task(task_id)
    result = service.complete_task(task_id)

    assert result.success is True
    assert "already complete" in result.message
