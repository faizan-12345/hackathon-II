# Todo CLI - Phase I In-Memory Application

A command-line todo manager built with Python 3.13+ demonstrating Spec-Driven Development with the Agentic Dev Stack.

## Features

- Add new tasks with descriptions
- View all tasks with completion status
- Mark tasks as complete
- Update task descriptions
- Delete tasks
- Clean CLI interface with numbered menu

## Requirements

- Python 3.13+
- UV package manager

## Installation

```bash
# Clone the repository
cd hackathon-II

# Create virtual environment and install dependencies
uv venv
uv pip install -e ".[dev]"
```

## Usage

Run the application:

```bash
uv run python -m src.main
```

## Running Tests

```bash
uv run pytest tests/ -v
```

## Architecture

The application follows a three-layer architecture:

- **CLI Layer** (`src/cli/`): User interaction and menu handling
- **Service Layer** (`src/services/`): Business logic and validation
- **Storage Layer** (`src/storage/`): Data persistence (in-memory)

## Project Structure

```
src/
├── cli/          # Command-line interface
├── services/     # Business logic
├── storage/      # Data storage
└── models/       # Data models

tests/
├── unit/         # Unit tests
└── integration/  # Integration tests
```

## Phase I Limitations

- Data is stored in-memory only (lost on exit)
- Single-user application
- No file or database persistence

Phase II will add database persistence and additional features.
