# Implementation Plan: In-Memory Console Todo Application (Phase I)

**Branch**: `001-console-todo-app` | **Date**: 2026-01-02 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-console-todo-app/spec.md`

## Summary

Build a menu-driven console application for managing todos in Python. The application uses a 3-layer architecture (CLI → Service → Model) with in-memory storage. All 5 CRUD operations (Add, View, Update, Delete, Mark Complete) are exposed through a numbered menu interface. The design prioritizes beginner readability and clean separation of concerns to enable smooth evolution to Phase II (Full-Stack Web App).

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: Python standard library only (no external packages)
**Storage**: In-memory (Python list of dataclass instances)
**Testing**: pytest with in-memory fixtures
**Target Platform**: Cross-platform console (Windows, macOS, Linux)
**Project Type**: Single project (CLI application)
**Performance Goals**: Instant response (<100ms for all operations)
**Constraints**: No persistence, no external services, single-user session
**Scale/Scope**: Unlimited todos per session (practical limit: available RAM)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Status | Evidence |
|-----------|--------|----------|
| I. Incremental Architecture | ✅ PASS | 3-layer design allows Phase II to swap storage layer without rewriting CLI or service |
| II. Simplicity First | ✅ PASS | Standard library only; simple data structures; self-documenting code |
| III. Separation of Concerns | ✅ PASS | CLI handles I/O, Service handles logic, Model defines data |
| IV. Production Readiness | ✅ PASS | Input validation at CLI boundary; clear error messages; no secrets |
| V. Spec-Driven Development | ✅ PASS | Full specification exists with 12 functional requirements |

**Phase I Standards Compliance**:

| Requirement | Status | Implementation |
|-------------|--------|----------------|
| Python 3.11+ | ✅ | Using Python 3.13+ |
| Console-based | ✅ | Menu-driven CLI with input() |
| In-memory only | ✅ | Python list storage |
| CRUD operations | ✅ | Add, View, Update, Delete, Complete |
| Standard library only | ✅ | No external dependencies |
| pytest testing | ✅ | Dev dependency only |

## Project Structure

### Documentation (this feature)

```text
specs/001-console-todo-app/
├── spec.md              # Feature specification
├── plan.md              # This file
├── research.md          # Technology decisions
├── data-model.md        # Todo entity definition
├── quickstart.md        # Setup instructions
├── contracts/
│   ├── service-interface.md  # TodoService contract
│   └── cli-interface.md      # Menu system contract
├── checklists/
│   └── requirements.md  # Spec quality checklist
└── tasks.md             # Task breakdown (created by /sp.tasks)
```

### Source Code (repository root)

```text
src/
├── __init__.py
├── main.py                    # Application entry point
├── models/
│   ├── __init__.py
│   └── todo.py                # Todo dataclass
├── services/
│   ├── __init__.py
│   └── todo_service.py        # CRUD business logic
└── cli/
    ├── __init__.py
    └── menu.py                # Menu display and input handling

tests/
├── __init__.py
├── unit/
│   ├── __init__.py
│   └── test_todo_service.py   # Service layer tests
└── integration/
    ├── __init__.py
    └── test_cli.py            # CLI flow tests (optional)

pyproject.toml                 # UV/pip configuration
```

**Structure Decision**: Single project structure selected. CLI application with clear layer separation. Each layer in its own subpackage under `src/` for clean imports and testability.

## Architecture

### Layer Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                     USER (Terminal)                         │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      CLI LAYER                              │
│  src/cli/menu.py                                           │
│  - Display menu                                            │
│  - Read user input                                         │
│  - Validate input format                                   │
│  - Display results/errors                                  │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    SERVICE LAYER                            │
│  src/services/todo_service.py                              │
│  - add(description) → Todo                                 │
│  - get_all() → list[Todo]                                  │
│  - get_by_id(id) → Todo | None                             │
│  - update(id, description) → Todo | None                   │
│  - delete(id) → bool                                       │
│  - mark_complete(id) → Todo | None                         │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                     MODEL LAYER                             │
│  src/models/todo.py                                        │
│  @dataclass Todo:                                          │
│    - id: int                                               │
│    - description: str                                      │
│    - completed: bool = False                               │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    IN-MEMORY STORAGE                        │
│  _todos: list[Todo]                                        │
│  _next_id: int = 1                                         │
└─────────────────────────────────────────────────────────────┘
```

### Data Flow

```
User Input → CLI.get_input() → validate → Service.method() → Storage → Service returns → CLI.display()
```

**Example: Add Todo**
1. User selects "1" (Add Todo)
2. CLI prompts for description
3. CLI validates non-empty input
4. CLI calls `service.add(description)`
5. Service creates Todo with next ID
6. Service appends to storage list
7. Service returns new Todo
8. CLI displays success message

## Key Design Decisions

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Data structure | `list[Todo]` | Simple, ordered, sufficient for in-memory scale |
| Todo representation | `@dataclass` | Type-safe, immutable-friendly, clear structure |
| ID strategy | Sequential int | User-friendly, predictable, easy to type |
| Menu input | Numbered + text aliases | Accessible to all users; case-insensitive |
| Error handling | Return None/bool + CLI messages | Clean separation; service doesn't know about display |
| Validation | CLI boundary | Fail fast; service assumes valid input |

## Complexity Tracking

> No violations. Design follows all constitution principles with minimum complexity.

| Aspect | Complexity Level | Justification |
|--------|------------------|---------------|
| Layers | 3 (minimum for separation) | CLI, Service, Model - required by constitution |
| External deps | 0 (standard lib only) | Phase I constraint |
| Files | 6 source files | One per concern; no premature splitting |
| Patterns | None | YAGNI - no patterns needed at this scale |

## Generated Artifacts

| Artifact | Path | Status |
|----------|------|--------|
| Research | `specs/001-console-todo-app/research.md` | ✅ Complete |
| Data Model | `specs/001-console-todo-app/data-model.md` | ✅ Complete |
| Service Contract | `specs/001-console-todo-app/contracts/service-interface.md` | ✅ Complete |
| CLI Contract | `specs/001-console-todo-app/contracts/cli-interface.md` | ✅ Complete |
| Quickstart | `specs/001-console-todo-app/quickstart.md` | ✅ Complete |
| Tasks | `specs/001-console-todo-app/tasks.md` | ⏳ Pending `/sp.tasks` |

## Next Steps

1. Run `/sp.tasks` to generate task breakdown
2. Implement in task order (Setup → Model → Service → CLI → Integration)
3. Run tests after each task
4. Validate against quickstart.md before completion
