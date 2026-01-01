# Feature Specification: In-Memory Todo CLI (Phase I)

**Feature Branch**: `001-in-memory-todo-cli`
**Created**: 2025-12-30
**Status**: Draft
**Input**: Phase I – Todo In-Memory Python Console App (Basic Level Functionality)

## Phase Context (Constitution Compliance)
- **Phase**: I (CLI)
- **User Isolation**: n/a (Local in-memory instance)
- **Interaction Model**: CLI (Interactive Console)

## Clarifications
### Session 2025-12-30
- Q: Should the app warn when exiting with active tasks? → A: Exit silently.
- Q: How should tasks be sorted in the list view? → A: Creation Date (Oldest first).
- Q: Should new tasks always start as 'pending'? → A: Always 'pending'.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Create and View Tasks (Priority: P1)
As a user, I want to add new todo tasks and see a list of all my tasks so I can keep track of my work.

**Why this priority**: Fundamental MVP requirement. Without creation and listing, the app has no value.

**Independent Test**: Start the app, add 3 tasks, and list them. Verify all 3 appear with IDs and pending status.

**Acceptance Scenarios**:
1. **Given** the app is running, **When** I choose 'Add Task' and enter "Buy milk", **Then** a new task is created with a unique ID and "pending" status.
2. **Given** I have added tasks, **When** I choose 'List Tasks', **Then** I see a formatted list showing IDs, titles, descriptions, creation timestamps, and "[ ]" status indicators.

---

### User Story 2 - Complete Tasks (Priority: P2)
As a user, I want to mark tasks as completed so I can see what I've accomplished.

**Why this priority**: Core productivity feature. Allows users to track progress.

**Independent Test**: Add a task, list tasks to find its ID, choose 'Complete Task', enter the ID, and list tasks again to verify status is "[x]".

**Acceptance Scenarios**:
1. **Given** a task with ID 1 exists and is pending, **When** I choose 'Complete Task' and enter ID 1, **Then** the task status changes to completed.
2. **Given** I am viewing the list, **When** a task is completed, **Then** it is displayed with "[x]".

---

### User Story 3 - Delete Tasks (Priority: P3)
As a user, I want to remove tasks from my list that are no longer relevant.

**Why this priority**: Essential for maintaining a clean list.

**Independent Test**: Add a task, note its ID, choose 'Delete Task', and verify it no longer appears in the list.

**Acceptance Scenarios**:
1. **Given** a task with ID 2 exists, **When** I choose 'Delete Task' and enter ID 2, **Then** the task is permanently removed from the in-memory store.

---

### Edge Cases
- **Invalid ID**: Entering a non-numeric or non-existent ID for completion/deletion should show a clear "ID not found" or "Invalid ID" error message without crashing.
- **Empty Title/Description**: System should require at least a title for task creation.
- **No Tasks**: Listing tasks when the store is empty should show "No tasks found" message.
- **Duplicate IDs**: System must ensure every added task gets a unique ID even if others are deleted.

## Requirements *(mandatory)*

### Functional Requirements
- **FR-001**: System MUST provide an interactive CLI menu (Add, List, Complete, Delete, Exit).
- **FR-002**: System MUST store tasks in an in-memory data structure (list or dict).
- **FR-003**: Each Todo item MUST have: ID (int), Title (string), Description (string), Status (enum: pending/completed), and CreatedAt (ISO timestamp).
- **FR-004**: System MUST automatically generate unique sequential IDs for new tasks.
- **FR-005**: System MUST handle invalid menu choices and invalid ID inputs gracefully.
- **FR-006**: System MUST exit immediately when 'Exit' is selected without confirmation or warning, regardless of task list state.
- **FR-007**: System MUST display tasks sorted by creation date (oldest first) in the 'List Tasks' view.
- **FR-008**: System MUST initialize all new tasks with 'pending' status.

### Key Entities *(include if feature involves data)*
- **TodoTask**: Represents a single work item. Attributes: `id`, `title`, `description`, `status`, `created_at`.

## Success Criteria *(mandatory)*

### Measurable Outcomes
- **SC-001**: Users can add and view a new task in under 10 keyboard interactions.
- **SC-002**: List view accurately reflects current state (pending vs completed) for up to 100 in-memory items.
- **SC-003**: 100% of invalid ID inputs result in a descriptive error message instead of an application crash.
- **SC-004**: App successfully exits and cleans up memory when the "Exit" command is selected.
