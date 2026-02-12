"""Integration tests for complete CLI workflow."""

import pytest

from src.models.task import TaskStatus
from src.services.task_service import TaskService
from src.storage.memory import MemoryStorage


def test_complete_workflow():
    """Test a complete workflow: add, view, complete, update, delete."""
    # Setup
    storage = MemoryStorage()
    service = TaskService(storage)

    # Step 1: Add tasks
    result1 = service.add_task("Buy groceries")
    assert result1.success is True
    task_id_1 = result1.data

    result2 = service.add_task("Write documentation")
    assert result2.success is True
    task_id_2 = result2.data

    # Step 2: View all tasks
    list_result = service.list_tasks()
    assert list_result.success is True
    assert len(list_result.data) == 2

    # Step 3: Mark first task complete
    complete_result = service.complete_task(task_id_1)
    assert complete_result.success is True

    # Verify completion
    get_result = service.get_task(task_id_1)
    assert get_result.data.status == TaskStatus.COMPLETE

    # Step 4: Update second task
    update_result = service.update_task(task_id_2, "Write comprehensive documentation")
    assert update_result.success is True

    # Verify update
    get_result2 = service.get_task(task_id_2)
    assert get_result2.data.description == "Write comprehensive documentation"

    # Step 5: Delete first task
    delete_result = service.delete_task(task_id_1)
    assert delete_result.success is True

    # Verify deletion
    final_list = service.list_tasks()
    assert len(final_list.data) == 1
    assert final_list.data[0].id == task_id_2


def test_error_handling_workflow():
    """Test error handling across operations."""
    storage = MemoryStorage()
    service = TaskService(storage)

    # Test 1: Invalid operations on non-existent task
    result = service.get_task(999)
    assert result.success is False

    result = service.complete_task(999)
    assert result.success is False

    result = service.update_task(999, "New description")
    assert result.success is False

    result = service.delete_task(999)
    assert result.success is False

    # Test 2: Invalid descriptions
    result = service.add_task("")
    assert result.success is False

    result = service.add_task("x" * 501)
    assert result.success is False


def test_id_persistence_workflow():
    """Test that IDs are not reused after deletion."""
    storage = MemoryStorage()
    service = TaskService(storage)

    # Add three tasks
    result1 = service.add_task("Task 1")
    result2 = service.add_task("Task 2")
    result3 = service.add_task("Task 3")

    id1 = result1.data
    id2 = result2.data
    id3 = result3.data

    # Delete second task
    service.delete_task(id2)

    # Add new task - should get ID 4, not reuse ID 2
    result4 = service.add_task("Task 4")
    id4 = result4.data

    assert id4 > id3
    assert id4 != id2


def test_rapid_operations_workflow():
    """Test rapid sequential operations without data corruption."""
    storage = MemoryStorage()
    service = TaskService(storage)

    # Rapidly add 10 tasks
    task_ids = []
    for i in range(10):
        result = service.add_task(f"Task {i+1}")
        assert result.success is True
        task_ids.append(result.data)

    # Verify all tasks exist
    list_result = service.list_tasks()
    assert len(list_result.data) == 10

    # Rapidly mark half as complete
    for i in range(0, 10, 2):
        result = service.complete_task(task_ids[i])
        assert result.success is True

    # Verify completion status
    for i, task_id in enumerate(task_ids):
        get_result = service.get_task(task_id)
        if i % 2 == 0:
            assert get_result.data.status == TaskStatus.COMPLETE
        else:
            assert get_result.data.status == TaskStatus.PENDING

    # Rapidly delete all tasks
    for task_id in task_ids:
        result = service.delete_task(task_id)
        assert result.success is True

    # Verify empty list
    list_result = service.list_tasks()
    assert len(list_result.data) == 0
