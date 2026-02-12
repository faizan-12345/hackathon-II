# Data Model: Todo In-Memory Python Console Application (Phase I)

**Feature**: 001-phase1-todo-cli
**Date**: 2026-02-07
**Status**: Complete

## Entities

### Task

Represents a single todo item in the system.

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | int | Unique, auto-generated, > 0 | Unique identifier for the task |
| description | str | 1-500 characters, non-empty | Text describing what needs to be done |
| status | TaskStatus | Enum (PENDING, COMPLETE) | Current completion state |
| created_at | datetime | Auto-set on creation | Timestamp when task was added |

**Validation Rules**:
- `description` must be 1-500 characters (FR-002)
- `id` is never reused after deletion (Edge Case: ID reuse)
- `status` defaults to PENDING on creation

**State Transitions**:
```
[Created] → PENDING → COMPLETE
                ↑         |
                └─────────┘ (no transition back in Phase I)
```

Note: Marking a completed task complete again is a no-op with informative message (US3 Scenario 3).

### TaskStatus (Enum)

| Value | Description |
|-------|-------------|
| PENDING | Task has not been completed |
| COMPLETE | Task has been marked as done |

## Storage Interface

Abstract interface that all storage implementations must follow:

```
StorageBase (Abstract)
├── add(task: Task) → int                    # Returns assigned ID
├── get(id: int) → Optional[Task]            # Returns task or None
├── get_all() → List[Task]                   # Returns all tasks
├── update(id: int, task: Task) → bool       # Returns success
├── delete(id: int) → bool                   # Returns success
└── exists(id: int) → bool                   # Check if ID exists
```

### MemoryStorage (Implementation)

| Internal Field | Type | Purpose |
|----------------|------|---------|
| _tasks | Dict[int, Task] | Task storage keyed by ID |
| _next_id | int | Counter for generating unique IDs |

**Behavior**:
- `add()`: Assigns `_next_id` to task, increments counter, stores task
- `get()`: Returns task from dict or None if not found
- `get_all()`: Returns list of all tasks (order not guaranteed)
- `update()`: Replaces task in dict if exists
- `delete()`: Removes task from dict if exists
- `exists()`: Returns True if ID in dict

## Service Layer Contracts

### TaskService

| Method | Input | Output | Description |
|--------|-------|--------|-------------|
| add_task | description: str | (bool, str, Optional[int]) | Validates and adds task |
| get_task | id: int | (bool, str, Optional[Task]) | Retrieves task by ID |
| list_tasks | — | (bool, str, List[Task]) | Returns all tasks |
| update_task | id: int, description: str | (bool, str, None) | Updates task description |
| delete_task | id: int | (bool, str, None) | Removes task |
| complete_task | id: int | (bool, str, None) | Marks task complete |

**Return Tuple Format**: `(success: bool, message: str, data: Optional[T])`
- `success`: True if operation succeeded
- `message`: Human-readable result message for CLI display
- `data`: Result data (task, ID, list) or None

## Relationships

```
┌─────────────────┐
│   TaskService   │ ← Uses storage interface
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  StorageBase    │ ← Abstract interface
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ MemoryStorage   │ ← Concrete implementation
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│      Task       │ ← Data entity
└─────────────────┘
```

## Phase II Transition Notes

For database persistence in Phase II:

1. Create `DatabaseStorage` implementing `StorageBase`
2. Replace `MemoryStorage` with `DatabaseStorage` in service initialization
3. No changes to `TaskService` or CLI layers
4. Add `id` to database as auto-increment primary key
5. Add migration for `tasks` table matching entity fields
