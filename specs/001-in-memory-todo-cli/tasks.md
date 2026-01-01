
---

description: "Task list for Phase I - In-Memory Todo CLI implementation"
---

# Tasks: In-Memory Todo CLI

**Input**: Design documents from `/specs/001-in-memory-todo-cli/`
**Prerequisites**: plan.md (required), spec.md (required)

**Tests**: Unit tests are required for the Storage and Model layers as specified in the implementation plan.

**Organization**: Tasks are grouped by logical development phases and user stories to ensure incremental delivery and isolation.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Source**: `src/todo/`
- **Tests**: `tests/`
- Paths follow the project structure defined in `plan.md`.

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and environment configuration

- [x] T001 Initialize Python environment using `uv init` and configure Python 3.13
- [x] T002 Create modular directory structure: `src/todo/`, `tests/`
- [x] T003 [P] Configure development tools: Add `pytest` to dependencies via `uv add --dev pytest`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core domain and storage infrastructure that MUST be complete before user stories

- [x] T004 Implement `Status` enum (pending, completed) in `src/todo/models.py`
- [x] T005 Implement `TodoTask` dataclass (id, title, description, status, created_at) in `src/todo/models.py`
- [x] T006 Implement `InMemoryStore` class with `tasks` dictionary and `next_id` counter in `src/todo/storage.py`
- [x] T007 [P] Create `tests/unit/test_models.py` to validate `TodoTask` initialization

**Checkpoint**: Foundation ready - Core domain and storage logic can now be used by the interface.

---

## Phase 3: User Story 1 - Create and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Allow users to add tasks and see a formatted list sorted by creation date (oldest first).

**Independent Test**: Add 3 tasks via the UI, choose 'List', and verify all appear with sequential IDs and timestamps.

### Implementation for User Story 1

- [x] T008 [US1] Implement `add_task(title, description)` in `src/todo/storage.py`
- [x] T009 [US1] Implement `get_all_tasks()` with sorting logic (oldest first) in `src/todo/storage.py`
- [x] T010 [US1] Create basic REPL loop with `Add` and `List` menu options in `src/todo/cli.py`
- [x] T011 [US1] Create application entry point in `src/todo/main.py`
- [x] T012 [P] [US1] Create `tests/unit/test_storage.py` and test `add_task` and `get_all_tasks` functions

**Checkpoint**: MVP Ready - User can now perform basic create/read operations.

---

## Phase 4: User Story 2 - Complete Tasks (Priority: P2)

**Goal**: Mark pending tasks as completed via their unique ID.

**Independent Test**: List tasks, toggle a pending task by ID, and verify its status is now "[x]" in the list view.

### Implementation for User Story 2

- [x] T013 [US2] Implement `complete_task(task_id)` in `src/todo/storage.py`
- [x] T014 [US2] Add 'Complete Task' option to the menu in `src/todo/cli.py`
- [x] T015 [P] [US2] Add test case for `complete_task` in `tests/unit/test_storage.py`

**Checkpoint**: User Story 2 ready - Tasks can now transition from pending to completed.

---

## Phase 5: User Story 3 - Delete Tasks (Priority: P3)

**Goal**: Remove tasks permanently from the list by ID.

**Independent Test**: Delete a task by ID and verify it is no longer returned by `get_all_tasks`.

### Implementation for User Story 3

- [x] T016 [US3] Implement `delete_task(task_id)` in `src/todo/storage.py`
- [x] T017 [US3] Add 'Delete Task' option to the menu in `src/todo/cli.py`
- [x] T018 [P] [US3] Add test case for `delete_task` in `tests/unit/test_storage.py`

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Error handling, edge cases, and final UI refinements.

- [x] T019 Implement empty state messages ("No tasks found") in `src/todo/cli.py`
- [x] T020 Implement input validation for non-numeric or non-existent IDs in `src/todo/cli.py`
- [x] T021 [P] Ensure all task operations handle empty titles gracefully per `spec.md`
- [x] T022 Implement immediate exit in `src/todo/cli.py` (Silent exit)
- [x] T023 Final code cleanup and PEP 8 compliance check

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies.
- **Foundational (Phase 2)**: Depends on T001-T003.
- **US1 (Phase 3)**: Depends on Phase 2 (Foundational logic).
- **US2 & US3 (Phase 4-5)**: Depend on US1 (CLI Foundation).
- **Polish (Phase 6)**: Depends on all stories.

### Implementation Strategy

1. **Foundation First**: models -> storage logic -> basic CLI loop.
2. **Feature by Feature**: US1 (Create/Read) -> US2 (Update) -> US3 (Delete).
3. **Validation**: Run `pytest` after each story implementation.
