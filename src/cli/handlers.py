"""Command handlers for CLI operations."""

from src.cli.menu import (
    display_error,
    display_message,
    display_tasks,
    get_task_description,
    get_task_id,
    pause,
)
from src.services.task_service import TaskService


def handle_add_task(service: TaskService) -> None:
    """
    Handle adding a new task.

    Args:
        service: TaskService instance
    """
    print("\n--- Add New Task ---")
    description = get_task_description()

    if not description:
        display_error("Task description cannot be empty")
        pause()
        return

    result = service.add_task(description)

    if result.success:
        display_message(result.message)
    else:
        display_error(result.message)

    pause()


def handle_view_tasks(service: TaskService) -> None:
    """
    Handle viewing all tasks.

    Args:
        service: TaskService instance
    """
    print("\n--- All Tasks ---")
    result = service.list_tasks()

    if result.success:
        display_tasks(result.data)
    else:
        display_error(result.message)

    pause()


def handle_complete_task(service: TaskService) -> None:
    """
    Handle marking a task as complete.

    Args:
        service: TaskService instance
    """
    print("\n--- Mark Task Complete ---")
    task_id_str = get_task_id()

    try:
        task_id = int(task_id_str)
    except ValueError:
        display_error("Invalid task ID. Please enter a number.")
        pause()
        return

    result = service.complete_task(task_id)

    if result.success:
        display_message(result.message)
    else:
        display_error(result.message)

    pause()


def handle_update_task(service: TaskService) -> None:
    """
    Handle updating a task's description.

    Args:
        service: TaskService instance
    """
    print("\n--- Update Task ---")
    task_id_str = get_task_id()

    try:
        task_id = int(task_id_str)
    except ValueError:
        display_error("Invalid task ID. Please enter a number.")
        pause()
        return

    new_description = get_task_description()

    if not new_description:
        display_error("Task description cannot be empty")
        pause()
        return

    result = service.update_task(task_id, new_description)

    if result.success:
        display_message(result.message)
    else:
        display_error(result.message)

    pause()


def handle_delete_task(service: TaskService) -> None:
    """
    Handle deleting a task.

    Args:
        service: TaskService instance
    """
    print("\n--- Delete Task ---")
    task_id_str = get_task_id()

    try:
        task_id = int(task_id_str)
    except ValueError:
        display_error("Invalid task ID. Please enter a number.")
        pause()
        return

    result = service.delete_task(task_id)

    if result.success:
        display_message(result.message)
    else:
        display_error(result.message)

    pause()


def handle_exit() -> None:
    """Handle application exit."""
    print("\n--- Exit ---")
    display_message("*** Warning: All data will be lost when you exit (in-memory storage)")
    print("\nThank you for using Todo List Manager!")
    print("Goodbye!")
