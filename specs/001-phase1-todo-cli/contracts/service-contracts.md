# Service Layer Contracts: Todo CLI (Phase I)

**Feature**: 001-phase1-todo-cli
**Date**: 2026-02-07

## Overview

This document defines the internal API contracts for the service layer. Since Phase I is a CLI application with no network API, these contracts define the programmatic interface between the CLI and service layers.

## TaskService Contract

### `add_task(description: str) → ServiceResult[int]`

Add a new task to the todo list.

**Input**:
| Parameter | Type | Constraints |
|-----------|------|-------------|
| description | str | 1-500 characters, non-empty after strip |

**Output**: `ServiceResult[int]`
| Field | Type | Description |
|-------|------|-------------|
| success | bool | True if task was added |
| message | str | Human-readable result message |
| data | int | Assigned task ID (on success) |

**Behavior**:
- Strips whitespace from description
- Validates length (1-500 chars)
- Creates task with PENDING status
- Returns assigned ID on success

**Error Cases**:
| Condition | success | message |
|-----------|---------|---------|
| Empty description | False | "Task description cannot be empty" |
| Description > 500 chars | False | "Task description cannot exceed 500 characters" |

---

### `get_task(id: int) → ServiceResult[Task]`

Retrieve a single task by ID.

**Input**:
| Parameter | Type | Constraints |
|-----------|------|-------------|
| id | int | Positive integer |

**Output**: `ServiceResult[Task]`
| Field | Type | Description |
|-------|------|-------------|
| success | bool | True if task found |
| message | str | Human-readable result message |
| data | Task | Task object (on success) |

**Error Cases**:
| Condition | success | message |
|-----------|---------|---------|
| ID not found | False | "Task {id} not found" |
| Invalid ID (≤ 0) | False | "Invalid task ID" |

---

### `list_tasks() → ServiceResult[List[Task]]`

Retrieve all tasks in the todo list.

**Input**: None

**Output**: `ServiceResult[List[Task]]`
| Field | Type | Description |
|-------|------|-------------|
| success | bool | Always True |
| message | str | Summary message |
| data | List[Task] | List of all tasks (may be empty) |

**Behavior**:
- Returns empty list if no tasks exist
- Order not guaranteed (dict iteration order)

---

### `update_task(id: int, description: str) → ServiceResult[None]`

Update the description of an existing task.

**Input**:
| Parameter | Type | Constraints |
|-----------|------|-------------|
| id | int | Positive integer, must exist |
| description | str | 1-500 characters, non-empty after strip |

**Output**: `ServiceResult[None]`
| Field | Type | Description |
|-------|------|-------------|
| success | bool | True if task was updated |
| message | str | Human-readable result message |
| data | None | Always None |

**Error Cases**:
| Condition | success | message |
|-----------|---------|---------|
| ID not found | False | "Task {id} not found" |
| Empty description | False | "Task description cannot be empty" |
| Description > 500 chars | False | "Task description cannot exceed 500 characters" |

---

### `delete_task(id: int) → ServiceResult[None]`

Remove a task from the todo list.

**Input**:
| Parameter | Type | Constraints |
|-----------|------|-------------|
| id | int | Positive integer |

**Output**: `ServiceResult[None]`
| Field | Type | Description |
|-------|------|-------------|
| success | bool | True if task was deleted |
| message | str | Human-readable result message |
| data | None | Always None |

**Behavior**:
- Task ID is not reused after deletion

**Error Cases**:
| Condition | success | message |
|-----------|---------|---------|
| ID not found | False | "Task {id} not found" |

---

### `complete_task(id: int) → ServiceResult[None]`

Mark a task as complete.

**Input**:
| Parameter | Type | Constraints |
|-----------|------|-------------|
| id | int | Positive integer, must exist |

**Output**: `ServiceResult[None]`
| Field | Type | Description |
|-------|------|-------------|
| success | bool | True if operation succeeded |
| message | str | Human-readable result message |
| data | None | Always None |

**Behavior**:
- Sets task status to COMPLETE
- If already complete, returns success with informative message

**Success Cases**:
| Condition | message |
|-----------|---------|
| Task marked complete | "Task {id} marked as complete" |
| Already complete | "Task {id} is already complete" |

**Error Cases**:
| Condition | success | message |
|-----------|---------|---------|
| ID not found | False | "Task {id} not found" |

---

## Type Definitions

### ServiceResult[T]

Generic result wrapper for service operations.

```python
from typing import TypeVar, Generic, NamedTuple, Optional

T = TypeVar('T')

class ServiceResult(NamedTuple, Generic[T]):
    success: bool
    message: str
    data: Optional[T]
```

### Task

Task entity (see data-model.md for full definition).

```python
from dataclasses import dataclass
from datetime import datetime
from enum import Enum

class TaskStatus(Enum):
    PENDING = "pending"
    COMPLETE = "complete"

@dataclass
class Task:
    id: int
    description: str
    status: TaskStatus
    created_at: datetime
```

---

## Storage Interface Contract

### StorageBase (Abstract)

```python
from abc import ABC, abstractmethod
from typing import Optional, List

class StorageBase(ABC):
    @abstractmethod
    def add(self, task: Task) -> int:
        """Add task and return assigned ID."""
        pass

    @abstractmethod
    def get(self, id: int) -> Optional[Task]:
        """Get task by ID or None if not found."""
        pass

    @abstractmethod
    def get_all(self) -> List[Task]:
        """Get all tasks."""
        pass

    @abstractmethod
    def update(self, id: int, task: Task) -> bool:
        """Update task, return True if found and updated."""
        pass

    @abstractmethod
    def delete(self, id: int) -> bool:
        """Delete task, return True if found and deleted."""
        pass

    @abstractmethod
    def exists(self, id: int) -> bool:
        """Check if task ID exists."""
        pass
```
