# Implementation Plan: In-Memory Todo CLI

**Branch**: `001-in-memory-todo-cli` | **Date**: 2025-12-31 | **Spec**: [specs/001-in-memory-todo-cli/spec.md](spec.md)
**Input**: Feature specification from `/specs/001-in-memory-todo-cli/spec.md`

## Summary
Implement a modular Phase I Todo CLI application in Python 3.13. The system will use an in-memory storage layer and provide a clean interactive REPL for managing tasks (Add, List, Complete, Delete). The approach follows Hexagonal Architecture principles to ensure core logic remains isolated from the CLI interface, facilitating future growth in Phases II-V.

## Technical Context
**Language/Version**: Python 3.13+
**Primary Dependencies**: Standard Library only (enum, dataclasses, datetime)
**Storage**: In-memory Python dictionary
**Testing**: pytest (unit tests for models and storage)
**Target Platform**: CLI (Interactive Console)
**Project Type**: Python Package (UV managed)
**Performance Goals**: Instant response for <1000 items
**Constraints**: No external dependencies beyond development tools (pytest)

## Constitution Check
*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### I. SDD Compliance
- [ ] Is this plan generated via sp.plan?
- [ ] Are all tasks referenced in tasks.md?

### II. Architecture & Tech Stack
- [x] Does it follow Hexagonal Architecture (Domain isolation)?
- [x] Does it use the Mandatory Stack (Python 3.13, UV)?
- [x] Is it stateless (In-memory, but designed for domain/infra separation)?

### III. Security & Isolation
- [x] Is every operation scoped to user_id? (N/A for Phase I, local only)
- [x] Are secrets managed via env/Dapr? (N/A for Phase I)

### IV. Infrastructure (Phases IV-V)
- [ ] Are Dapr building blocks used for infra abstraction?
- [ ] Is the infrastructure declarative (Helm/Docker)?
- [ ] Is MCP used for agent interaction?

## Project Structure

### Documentation (this feature)
```text
specs/001-in-memory-todo-cli/
├── plan.md              # This file
├── spec.md              # Requirements
├── data-model.md        # Task schema
└── tasks.md             # Implementation roadmap
```

### Source Code (repository root)
```text
src/todo/
├── models.py           # Domain entities (TodoTask)
├── storage.py          # Data access (In-memory dict)
├── cli.py              # User interface (Menu and REPL)
└── main.py             # Entry point
```

**Structure Decision**: Option 1 (Single Project) with modular separation between domain, infrastructure, and interface.

## High-Level Implementation Phases
1. **Project Initialization & Setup**: Configure UV environment and folder structure.
2. **Task Data Model**: Implement `TodoTask` dataclass in `models.py`.
3. **In-Memory Storage Layer**: Implement `InMemoryStore` in `storage.py`.
4. **CLI Foundation**: Implement the main REPL loop and menu in `cli.py`.
5. **Implement Add & List**: Core write/read functionality.
6. **Implement Status Toggle & Delete**: Update and remove logic.
7. **Implement Exit & Polish**: Error handling and graceful shutdown.
8. **Unit Testing**: Validate core storage logic with pytest.

## Module Responsibilities
- `src/todo/models.py`: Defines the `Status` enum and `TodoTask` dataclass. Handles creation timestamps.
- `src/todo/storage.py`: Manages the in-memory life cycle of tasks. Handles unique ID generation and sorting logic.
- `src/todo/cli.py`: Handles all `input()` and `print()` calls. Decouples user interactions from storage state.
- `src/todo/main.py`: Bootstraps the application and starts the CLI loop.

## Dependency Flow
`models.py` (Domain) ← `storage.py` (Repo) ← `cli.py` (Interface) ← `main.py` (Entry)

## Incremental Testing Approach
Progress will be validated after Phase 4 (CLI Loop) by running `python -m src.todo.main`. Core logic (Storage/Models) will be verified using `pytest tests/unit/`.

## Risk Mitigation
By using a modular structure (Hexagonal Architecture), we avoid "spaghetti" code where UI logic is mixed with data management. This ensures that when we move to Phase II (Database/Web), the UI and Storage components can be swapped or extended without rewriting the core `TodoTask` logic.

## Constraints & Reminders
- Strictly standard library only for Phase I.
- Use `UV` for the environment.
- No manual coding: all implementation by Claude Code via `tasks.md`.

## Next Steps
This plan is ready for `sp.tasks` to perform structured task decomposition.
Each resulting task will be implemented sequentially via Claude Code.
