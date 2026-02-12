# Implementation Plan: Todo In-Memory Python Console Application (Phase I)

**Branch**: `001-phase1-todo-cli` | **Date**: 2026-02-07 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-phase1-todo-cli/spec.md`

## Summary

Build a command-line todo manager that runs entirely in-memory using Python 3.13+ with UV as the package manager. The application provides 5 core features (add, view, update, delete, mark complete) through a text-based menu interface. Architecture follows a three-layer design (CLI → Service → Storage) to enable seamless transition to Phase II database persistence.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: None (standard library only per NFR-002)
**Package Manager**: UV (for project initialization and dependency management)
**Storage**: In-memory dictionary-based storage
**Testing**: pytest (development dependency only)
**Target Platform**: Cross-platform (Windows, macOS, Linux terminals)
**Project Type**: Single project (CLI application)
**Performance Goals**: <1 second response time per operation (NFR-003)
**Constraints**: No external runtime dependencies; standard library only
**Scale/Scope**: Single-user, session-scoped data, ~100 tasks typical usage

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Phase I Constraints (from Constitution)

| Constraint | Requirement | Status |
|------------|-------------|--------|
| Database | No external database; in-memory persistence only | ✅ PASS |
| Interface | Console-based interaction (CLI) | ✅ PASS |
| Dependencies | Standard library preferred; minimize external packages | ✅ PASS |
| Storage | Session memory; data persists during runtime only | ✅ PASS |
| Testing | Unit tests for all core logic | ✅ PLANNED |

### Core Principles Verification

| Principle | Phase I Application | Status |
|-----------|---------------------|--------|
| I. Correctness | Unit tests for all core logic; acceptance scenarios testable | ✅ PASS |
| II. Modularity | Three-layer architecture (CLI, Service, Storage) | ✅ PASS |
| III. Scalability | Storage abstraction enables Phase II database swap | ✅ PASS |
| IV. Maintainability | PEP8, type hints, module documentation | ✅ PASS |
| V. Security | N/A for Phase I (no auth/network) | ✅ N/A |
| VI. AI-Native | N/A for Phase I (no AI integration) | ✅ N/A |

**Gate Status**: ✅ PASSED - No violations

## Project Structure

### Documentation (this feature)

```text
specs/001-phase1-todo-cli/
├── spec.md              # Feature specification
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── checklists/          # Quality checklists
│   └── requirements.md  # Spec validation checklist
└── tasks.md             # Phase 2 output (/sp.tasks command)
```

### Source Code (repository root)

```text
src/
├── __init__.py          # Package marker
├── main.py              # Application entry point
├── cli/
│   ├── __init__.py
│   ├── menu.py          # Menu display and input handling
│   └── handlers.py      # Command handlers (add, view, etc.)
├── services/
│   ├── __init__.py
│   └── task_service.py  # Business logic for task operations
├── storage/
│   ├── __init__.py
│   ├── base.py          # Abstract storage interface
│   └── memory.py        # In-memory implementation
└── models/
    ├── __init__.py
    └── task.py          # Task dataclass

tests/
├── __init__.py
├── conftest.py          # Shared fixtures
├── unit/
│   ├── __init__.py
│   ├── test_task_model.py
│   ├── test_task_service.py
│   └── test_memory_storage.py
└── integration/
    ├── __init__.py
    └── test_cli_workflow.py

pyproject.toml           # UV project configuration
```

**Structure Decision**: Single project layout selected. The three-layer architecture (cli → services → storage) with abstract storage interface ensures Phase II can swap `storage/memory.py` for `storage/database.py` without touching service or CLI code.

## Layer Responsibilities

### CLI Layer (`src/cli/`)

- Display menu and capture user input
- Parse and validate user commands
- Format output for terminal display
- Handle keyboard interrupts gracefully
- No business logic; delegates to service layer

### Service Layer (`src/services/`)

- Implement business rules (validation, ID generation)
- Orchestrate storage operations
- Return result objects (success/failure with messages)
- Stateless; all state in storage layer

### Storage Layer (`src/storage/`)

- Abstract interface defining CRUD operations
- In-memory implementation using Python dict
- Maintains ID sequence counter
- Thread-safe not required (single-user Phase I)

### Model Layer (`src/models/`)

- Task dataclass with ID, description, status, created timestamp
- Immutable after creation (use service to update)
- Type hints for all fields

## Complexity Tracking

> No violations detected; no complexity justifications needed.

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| (none) | — | — |

## Key Design Decisions

### D1: Abstract Storage Interface

**Decision**: Define `StorageBase` abstract class that both in-memory and future database implementations inherit.

**Rationale**: Constitution Principle III (Scalability) requires Phase I → II transition without service logic changes. Abstract interface ensures storage is swappable.

### D2: Dataclass for Task Model

**Decision**: Use Python `dataclasses.dataclass` with frozen=False for Task entity.

**Rationale**: Standard library, type-safe, minimal boilerplate. Not frozen because status updates are needed.

### D3: ID Generation in Storage Layer

**Decision**: Storage layer owns ID sequence; auto-increments on add.

**Rationale**: Ensures IDs are unique within storage scope. Enables future database to use auto-increment primary keys.

### D4: Result Objects for Service Returns

**Decision**: Service methods return `(success: bool, message: str, data: Optional[T])` tuples.

**Rationale**: Enables CLI to display appropriate messages without catching exceptions for expected cases (task not found, validation errors).
