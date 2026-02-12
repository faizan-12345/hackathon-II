# Quick Start Guide: Todo CLI

## Prerequisites

- Python 3.13 or higher
- UV package manager

## Installation

1. Navigate to the project directory:
```bash
cd D:\Users\faiza\Documents\hackathon-II
```

2. Create a virtual environment and install dependencies:
```bash
uv venv
uv pip install -e ".[dev]"
```

## Running the Application

Start the Todo CLI:
```bash
uv run python -m src.main
```

## Using the Application

### Main Menu
```
========================================
Todo List Manager
========================================
1. Add a new task
2. View all tasks
3. Mark task as complete
4. Update task description
5. Delete a task
6. Exit
========================================
```

### Example Workflow

1. **Add a task**:
   - Select option `1`
   - Enter description: "Buy groceries"
   - Task is created with unique ID

2. **View all tasks**:
   - Select option `2`
   - See all tasks with their status and IDs

3. **Mark task complete**:
   - Select option `3`
   - Enter task ID (e.g., `1`)
   - Task status changes to complete `[X]`

4. **Update task description**:
   - Select option `4`
   - Enter task ID
   - Enter new description

5. **Delete a task**:
   - Select option `5`
   - Enter task ID
   - Task is removed from list

6. **Exit**:
   - Select option `6`
   - Application exits with warning about data loss

## Running Tests

Run all tests:
```bash
uv run pytest tests/ -v
```

Run specific test file:
```bash
uv run pytest tests/unit/test_task_service.py -v
```

Run with coverage:
```bash
uv run pytest tests/ --cov=src --cov-report=html
```

## Key Features

- ✅ Add tasks with descriptions (1-500 characters)
- ✅ View all tasks with completion status
- ✅ Mark tasks as complete
- ✅ Update task descriptions
- ✅ Delete tasks
- ✅ Unique auto-generated task IDs
- ✅ IDs never reused after deletion
- ✅ Clear error messages for invalid operations
- ✅ Keyboard interrupt (Ctrl+C) handling

## Important Notes

1. **Data Persistence**: All data is stored in-memory only. When you exit the application, all tasks are lost. This is by design for Phase I.

2. **Task IDs**: IDs are auto-assigned starting from 1 and increment with each new task. Deleted IDs are never reused.

3. **Description Length**: Task descriptions must be between 1 and 500 characters.

4. **Completion Status**:
   - `[ ]` indicates a pending task
   - `[X]` indicates a completed task

## Troubleshooting

### "Module not found" error
Make sure you're running from within the virtual environment:
```bash
source .venv/Scripts/activate  # Windows
source .venv/bin/activate      # Linux/Mac
```

### Tests fail
Ensure pytest is installed:
```bash
uv pip install pytest
```

### Application won't start
Check Python version:
```bash
python --version  # Should be 3.13 or higher
```

## Architecture Overview

```
CLI Layer (menu.py, handlers.py)
    ↓
Service Layer (task_service.py)
    ↓
Storage Layer (memory.py)
    ↓
Data Model (task.py)
```

This three-layer architecture ensures clean separation of concerns and enables future database persistence in Phase II.

## Example Session

```
*** Welcome to Todo List Manager! ***
Manage your tasks efficiently from the command line.

========================================
Todo List Manager
========================================
1. Add a new task
2. View all tasks
3. Mark task as complete
4. Update task description
5. Delete a task
6. Exit
========================================

Enter your choice (1-6): 1

--- Add New Task ---
Enter task description: Buy groceries

Task 1 added successfully

Press Enter to continue...

Enter your choice (1-6): 2

--- All Tasks ---

============================================================
Status   ID     Description
============================================================
[ ]      1      Buy groceries
============================================================
Total: 1 task

Press Enter to continue...

Enter your choice (1-6): 3

--- Mark Task Complete ---
Enter task ID: 1

Task 1 marked as complete

Press Enter to continue...

Enter your choice (1-6): 2

--- All Tasks ---

============================================================
Status   ID     Description
============================================================
[X]      1      Buy groceries
============================================================
Total: 1 task

Press Enter to continue...

Enter your choice (1-6): 6

--- Exit ---

*** Warning: All data will be lost when you exit (in-memory storage)

Thank you for using Todo List Manager!
Goodbye!
```

## Next Steps

- Explore the test suite in `tests/` to understand the application behavior
- Review the implementation in `src/` to see the three-layer architecture
- Check `specs/001-phase1-todo-cli/` for detailed specifications
- Prepare for Phase II: database persistence and API endpoints
