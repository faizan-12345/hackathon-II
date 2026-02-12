"""Menu display and input handling for CLI."""


def display_menu() -> None:
    """Display the main menu options."""
    print("\n" + "=" * 40)
    print("Todo List Manager")
    print("=" * 40)
    print("1. Add a new task")
    print("2. View all tasks")
    print("3. Mark task as complete")
    print("4. Update task description")
    print("5. Delete a task")
    print("6. Exit")
    print("=" * 40)


def get_menu_choice() -> str:
    """
    Get menu choice from user.

    Returns:
        User's menu selection as string
    """
    return input("\nEnter your choice (1-6): ").strip()


def validate_menu_choice(choice: str) -> tuple[bool, int]:
    """
    Validate menu choice is numeric and in range.

    Args:
        choice: User input string

    Returns:
        Tuple of (is_valid, choice_as_int)
    """
    try:
        choice_int = int(choice)
        if 1 <= choice_int <= 6:
            return True, choice_int
        return False, 0
    except ValueError:
        return False, 0


def get_task_description() -> str:
    """
    Prompt user for task description.

    Returns:
        Task description string
    """
    return input("Enter task description: ").strip()


def get_task_id() -> str:
    """
    Prompt user for task ID.

    Returns:
        Task ID as string
    """
    return input("Enter task ID: ").strip()


def display_message(message: str) -> None:
    """
    Display a message to the user.

    Args:
        message: Message text to display
    """
    print(f"\n{message}")


def display_error(message: str) -> None:
    """
    Display an error message to the user.

    Args:
        message: Error message text
    """
    print(f"\nError: {message}")


def display_tasks(tasks: list) -> None:
    """
    Display a list of tasks in formatted output.

    Args:
        tasks: List of Task objects to display
    """
    if not tasks:
        print("\nNo tasks found. Your todo list is empty!")
        return

    print(f"\n{'=' * 60}")
    print(f"{'Status':<8} {'ID':<6} {'Description'}")
    print(f"{'=' * 60}")

    for task in tasks:
        status_icon = "X" if task.status.value == "complete" else " "
        print(f"[{status_icon}]      {task.id:<6} {task.description}")

    print(f"{'=' * 60}")
    print(f"Total: {len(tasks)} task{'s' if len(tasks) != 1 else ''}")


def pause() -> None:
    """Wait for user to press Enter before continuing."""
    input("\nPress Enter to continue...")
