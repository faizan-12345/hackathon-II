"""Main entry point for Todo CLI application."""

from src.cli.handlers import (
    handle_add_task,
    handle_complete_task,
    handle_delete_task,
    handle_exit,
    handle_update_task,
    handle_view_tasks,
)
from src.cli.menu import display_error, display_menu, get_menu_choice, validate_menu_choice
from src.services.task_service import TaskService
from src.storage.memory import MemoryStorage


def main() -> None:
    """Main application loop."""
    # Initialize storage and service
    storage = MemoryStorage()
    service = TaskService(storage)

    print("\n*** Welcome to Todo List Manager! ***")
    print("Manage your tasks efficiently from the command line.")

    running = True
    while running:
        try:
            display_menu()
            choice = get_menu_choice()

            is_valid, choice_int = validate_menu_choice(choice)

            if not is_valid:
                display_error("Invalid choice. Please enter a number between 1 and 6.")
                continue

            # Handle menu choices
            if choice_int == 1:
                handle_add_task(service)
            elif choice_int == 2:
                handle_view_tasks(service)
            elif choice_int == 3:
                handle_complete_task(service)
            elif choice_int == 4:
                handle_update_task(service)
            elif choice_int == 5:
                handle_delete_task(service)
            elif choice_int == 6:
                handle_exit()
                running = False

        except KeyboardInterrupt:
            print("\n\n*** Keyboard interrupt detected! ***")
            handle_exit()
            running = False
        except Exception as e:
            display_error(f"An unexpected error occurred: {e}")
            continue


if __name__ == "__main__":
    main()
