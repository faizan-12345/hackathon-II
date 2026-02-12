# Quickstart: Todo In-Memory Python Console Application (Phase I)

**Feature**: 001-phase1-todo-cli
**Date**: 2026-02-07

## Prerequisites

- Python 3.13 or higher
- UV package manager

### Installing UV

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

## Setup

### 1. Clone and Navigate

```bash
cd hackathon-II
```

### 2. Initialize Project with UV

```bash
uv init
uv python pin 3.13
```

### 3. Install Development Dependencies

```bash
uv add --dev pytest
```

## Running the Application

```bash
uv run python -m src.main
```

Or directly:

```bash
uv run python src/main.py
```

## Usage

The application displays a numbered menu:

```
=== Todo Manager ===
1. Add task
2. View tasks
3. Mark task complete
4. Update task
5. Delete task
6. Exit

Select option:
```

### Example Session

```
=== Todo Manager ===
1. Add task
2. View tasks
3. Mark task complete
4. Update task
5. Delete task
6. Exit

Select option: 1
Enter task description: Buy groceries
✓ Task added with ID: 1

Select option: 1
Enter task description: Call mom
✓ Task added with ID: 2

Select option: 2

=== Your Tasks ===
[1] [ ] Buy groceries
[2] [ ] Call mom

Select option: 3
Enter task ID to complete: 1
✓ Task 1 marked as complete

Select option: 2

=== Your Tasks ===
[1] [✓] Buy groceries
[2] [ ] Call mom

Select option: 6
Goodbye! Note: All tasks will be lost.
```

## Running Tests

```bash
# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=src

# Run specific test file
uv run pytest tests/unit/test_task_service.py
```

## Project Structure

```
src/
├── main.py              # Entry point
├── cli/
│   ├── menu.py          # Menu display
│   └── handlers.py      # Command handlers
├── services/
│   └── task_service.py  # Business logic
├── storage/
│   ├── base.py          # Storage interface
│   └── memory.py        # In-memory storage
└── models/
    └── task.py          # Task entity

tests/
├── unit/                # Unit tests
└── integration/         # Integration tests
```

## Troubleshooting

### Python version mismatch

```bash
uv python install 3.13
uv python pin 3.13
```

### Module not found

Ensure you're running from the project root:

```bash
cd hackathon-II
uv run python -m src.main
```

### Tests failing

```bash
# Reinstall dependencies
uv sync
uv run pytest -v
```

## Next Steps

After Phase I is complete:

1. Run `/sp.tasks` to generate implementation tasks
2. Execute tasks via Claude Code
3. Validate all acceptance scenarios pass
4. Proceed to Phase II (database persistence)
