# Tasks: Todo In-Memory Python Console Application (Phase I)

**Input**: Design documents from `/specs/001-phase1-todo-cli/`
**Prerequisites**: plan.md (required), spec.md (required), data-model.md, contracts/service-contracts.md

**Tests**: Unit tests are included as required by Constitution Principle I (Correctness) and NFR-005.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths follow plan.md structure

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project directory structure per plan.md in src/
- [x] T002 Initialize Python project with UV and pin Python 3.13+ in pyproject.toml
- [x] T003 [P] Add pytest as development dependency via UV
- [x] T004 [P] Create package __init__.py files in src/, src/cli/, src/services/, src/storage/, src/models/
- [x] T005 [P] Create test directory structure with tests/, tests/unit/, tests/integration/, and __init__.py files

**Checkpoint**: Project structure ready for foundational implementation

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**CRITICAL**: No user story work can begin until this phase is complete

- [x] T006 Create TaskStatus enum (PENDING, COMPLETE) in src/models/task.py
- [x] T007 Create Task dataclass with id, description, status, created_at fields in src/models/task.py
- [x] T008 Create StorageBase abstract class with CRUD interface in src/storage/base.py
- [x] T009 Implement MemoryStorage class with dict-based storage in src/storage/memory.py
- [x] T010 Create ServiceResult NamedTuple type in src/services/task_service.py
- [x] T011 Implement TaskService class with storage injection in src/services/task_service.py
- [x] T012 [P] Create shared test fixtures (storage, service instances) in tests/conftest.py

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Stories 1+2 - Add Task + View Tasks (Priority: P1) MVP

**Goal**: Enable users to add tasks and view all tasks - the minimum viable product

**Independent Test**: Launch app, add a task with description, view tasks to see it listed with ID and status

### Tests for User Stories 1+2

- [x] T013 [P] [US1] Unit test for add_task validation (empty, too long) in tests/unit/test_task_service.py
- [x] T014 [P] [US1] Unit test for add_task success and ID assignment in tests/unit/test_task_service.py
- [x] T015 [P] [US2] Unit test for list_tasks (empty, with tasks) in tests/unit/test_task_service.py
- [x] T016 [P] Unit test for Task model creation and defaults in tests/unit/test_task_model.py
- [x] T017 [P] Unit test for MemoryStorage add/get/get_all operations in tests/unit/test_memory_storage.py

### Implementation for User Stories 1+2

- [x] T018 [US1] Implement add_task method with validation in src/services/task_service.py
- [x] T019 [US2] Implement list_tasks method in src/services/task_service.py
- [x] T020 [US1+2] Create menu display function with numbered options in src/cli/menu.py
- [x] T021 [US1] Implement handle_add_task CLI handler in src/cli/handlers.py
- [x] T022 [US2] Implement handle_view_tasks CLI handler in src/cli/handlers.py
- [x] T023 [US1+2] Create main application loop with menu in src/main.py

**Checkpoint**: MVP complete - users can add and view tasks

---

## Phase 4: User Story 6 - Exit Application (Priority: P1)

**Goal**: Enable users to exit the application gracefully

**Independent Test**: Select exit option, verify goodbye message and clean termination

### Implementation for User Story 6

- [x] T024 [US6] Add exit option to menu display in src/cli/menu.py
- [x] T025 [US6] Implement handle_exit with data loss warning in src/cli/handlers.py
- [x] T026 [US6] Add exit handling to main loop in src/main.py

**Checkpoint**: Core P1 features complete - add, view, exit all functional

---

## Phase 5: User Story 3 - Mark Task Complete (Priority: P2)

**Goal**: Enable users to mark tasks as complete to track progress

**Independent Test**: Add a task, mark it complete by ID, view tasks to see status change

### Tests for User Story 3

- [x] T027 [P] [US3] Unit test for complete_task (success, not found, already complete) in tests/unit/test_task_service.py

### Implementation for User Story 3

- [x] T028 [US3] Implement complete_task method in src/services/task_service.py
- [x] T029 [US3] Add mark complete option to menu in src/cli/menu.py
- [x] T030 [US3] Implement handle_complete_task CLI handler in src/cli/handlers.py

**Checkpoint**: Task completion tracking functional

---

## Phase 6: User Story 4 - Update Task Description (Priority: P3)

**Goal**: Enable users to update task descriptions to correct mistakes

**Independent Test**: Add a task, update its description by ID, view tasks to see new description

### Tests for User Story 4

- [x] T031 [P] [US4] Unit test for update_task (success, not found, invalid description) in tests/unit/test_task_service.py

### Implementation for User Story 4

- [x] T032 [US4] Implement update_task method in src/services/task_service.py
- [x] T033 [US4] Add update option to menu in src/cli/menu.py
- [x] T034 [US4] Implement handle_update_task CLI handler in src/cli/handlers.py

**Checkpoint**: Task editing functional

---

## Phase 7: User Story 5 - Delete Task (Priority: P3)

**Goal**: Enable users to delete tasks they no longer need

**Independent Test**: Add a task, delete it by ID, view tasks to confirm removal

### Tests for User Story 5

- [x] T035 [P] [US5] Unit test for delete_task (success, not found) in tests/unit/test_task_service.py
- [x] T036 [P] [US5] Unit test for MemoryStorage delete and ID non-reuse in tests/unit/test_memory_storage.py

### Implementation for User Story 5

- [x] T037 [US5] Implement delete_task method in src/services/task_service.py
- [x] T038 [US5] Add delete option to menu in src/cli/menu.py
- [x] T039 [US5] Implement handle_delete_task CLI handler in src/cli/handlers.py

**Checkpoint**: All 5 core features complete

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T040 Add input validation for menu selection (non-numeric, out of range) in src/cli/menu.py
- [x] T041 Add keyboard interrupt (Ctrl+C) handling in src/main.py
- [x] T042 [P] Integration test for full CLI workflow in tests/integration/test_cli_workflow.py
- [x] T043 Validate all acceptance scenarios from spec.md pass
- [x] T044 Run quickstart.md setup and usage validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories 1+2 (Phase 3)**: Depend on Foundational phase completion
- **User Story 6 (Phase 4)**: Depends on Phase 3 (menu exists)
- **User Story 3 (Phase 5)**: Depends on Phase 3 (add/view exist)
- **User Story 4 (Phase 6)**: Depends on Phase 3 (add/view exist)
- **User Story 5 (Phase 7)**: Depends on Phase 3 (add/view exist)
- **Polish (Phase 8)**: Depends on all user stories being complete

### User Story Dependencies

- **User Stories 1+2 (P1)**: Can start after Foundational - No dependencies on other stories
- **User Story 6 (P1)**: Depends on menu from US1+2
- **User Story 3 (P2)**: Depends on US1+2 for task existence - independently testable
- **User Story 4 (P3)**: Depends on US1+2 for task existence - independently testable
- **User Story 5 (P3)**: Depends on US1+2 for task existence - independently testable

### Within Each User Story

- Tests MUST be written and FAIL before implementation
- Models before services
- Services before CLI handlers
- CLI handlers before main loop integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel (T003, T004, T005)
- Foundation T012 (fixtures) can run in parallel once models/storage exist
- All unit tests within a phase marked [P] can run in parallel
- Phases 5, 6, 7 (US3, US4, US5) could run in parallel if resources allow

---

## Parallel Example: Phase 3 Tests

```bash
# Launch all tests for Phase 3 together:
Task: "T013 Unit test for add_task validation"
Task: "T014 Unit test for add_task success"
Task: "T015 Unit test for list_tasks"
Task: "T016 Unit test for Task model"
Task: "T017 Unit test for MemoryStorage"
```

---

## Implementation Strategy

### MVP First (User Stories 1+2+6)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Stories 1+2 (Add + View)
4. Complete Phase 4: User Story 6 (Exit)
5. **STOP and VALIDATE**: Run app, add tasks, view them, exit
6. All P1 user stories functional

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add US1+2 → Test add/view → MVP functional
3. Add US6 → Test exit → Core complete
4. Add US3 → Test completion → Progress tracking
5. Add US4 → Test update → Editing works
6. Add US5 → Test delete → Full feature set
7. Polish → All edge cases handled

### Single Developer Strategy

Execute phases sequentially:
1. Phase 1 (Setup): ~5 tasks
2. Phase 2 (Foundation): ~7 tasks
3. Phase 3 (US1+2): ~11 tasks
4. Phase 4 (US6): ~3 tasks
5. Phase 5 (US3): ~4 tasks
6. Phase 6 (US4): ~4 tasks
7. Phase 7 (US5): ~5 tasks
8. Phase 8 (Polish): ~5 tasks

---

## Notes

- [P] tasks = different files, no dependencies on incomplete tasks
- [Story] label maps task to specific user story for traceability
- Each user story is independently testable after completion
- Run tests after each task to verify no regressions
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
