# Tasks: In-Memory Console Todo Application (Phase I)

**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required), data-model.md, contracts/, research.md, quickstart.md

**Tests**: Not requested in specification. Tasks focus on implementation only.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2, etc.)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths follow plan.md structure: `src/models/`, `src/services/`, `src/cli/`

---

## Phase 1: Setup

**Purpose**: Project initialization and basic structure

- [x] T001 Create project directory structure per plan.md: `src/`, `src/models/`, `src/services/`, `src/cli/`, `tests/`
- [x] T002 Create pyproject.toml with Python 3.13+ requirement and UV configuration
- [x] T003 [P] Create src/__init__.py with package initialization
- [x] T004 [P] Create src/models/__init__.py with package initialization
- [x] T005 [P] Create src/services/__init__.py with package initialization
- [x] T006 [P] Create src/cli/__init__.py with package initialization
- [x] T007 [P] Create tests/__init__.py with package initialization

**Checkpoint**: Project structure ready. `uv pip install -e .` should succeed.

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**CRITICAL**: No user story work can begin until this phase is complete

- [x] T008 Create Todo dataclass in src/models/todo.py with id (int), description (str), completed (bool=False) per data-model.md
- [x] T009 Create TodoService class skeleton in src/services/todo_service.py with _todos list and _next_id counter per service-interface.md
- [x] T010 Create TodoCLI class skeleton in src/cli/menu.py with __init__(service) and run() method signature per cli-interface.md
- [x] T011 Create src/main.py entry point that instantiates TodoService, TodoCLI, and calls cli.run()

**Checkpoint**: Foundation ready - `python -m src.main` should start without errors (empty menu loop acceptable).

---

## Phase 3: User Story 1 & 2 - Add and View Todos (Priority: P1)

**Goal**: Enable users to add todos and view the todo list - the core MVP functionality

**Independent Test**: Run app, add a todo with description "Test todo", view todos, verify it appears with ID 1 and status incomplete

### Implementation for US1 (Add Todo) and US2 (View Todos)

- [x] T012 [US1] Implement TodoService.add() method in src/services/todo_service.py: validate description (non-empty, max 200 chars), create Todo with next ID, append to list, increment counter, return Todo
- [x] T013 [US2] Implement TodoService.get_all() method in src/services/todo_service.py: return list of all todos
- [x] T014 [US1] Implement TodoCLI.handle_add() in src/cli/menu.py: prompt for description, validate input, call service.add(), display success/error message per cli-interface.md
- [x] T015 [US2] Implement TodoCLI.handle_view() in src/cli/menu.py: call service.get_all(), format and display todos table with ID/Status/Description columns, handle empty list per cli-interface.md
- [x] T016 Implement TodoCLI.display_menu() in src/cli/menu.py: show main menu with options 1-6 per cli-interface.md
- [x] T017 Implement TodoCLI.get_choice() in src/cli/menu.py: read input, normalize (case-insensitive, handle text aliases), validate menu range 1-6
- [x] T018 Implement TodoCLI.run() main loop in src/cli/menu.py: display menu, get choice, dispatch to handlers, loop until exit

**Checkpoint**: Users can add todos and view them. MVP complete - application delivers core value.

---

## Phase 4: User Story 6 - Exit Application (Priority: P1)

**Goal**: Enable users to exit the application gracefully

**Independent Test**: Run app, select exit option (6 or "exit"), verify goodbye message and clean termination

### Implementation for US6 (Exit)

- [x] T019 [US6] Implement exit handling in TodoCLI.run() in src/cli/menu.py: detect exit choice, display goodbye message per cli-interface.md, break loop and return

**Checkpoint**: Application has complete startup-to-exit flow. All P1 stories functional.

---

## Phase 5: User Story 3 - Mark Todo as Complete (Priority: P2)

**Goal**: Enable users to mark todos as complete to track progress

**Independent Test**: Add a todo, mark it complete by ID, view todos, verify status shows completed

### Implementation for US3 (Mark Complete)

- [x] T020 [US3] Implement TodoService.get_by_id() method in src/services/todo_service.py: search list for matching ID, return Todo or None
- [x] T021 [US3] Implement TodoService.mark_complete() method in src/services/todo_service.py: find todo by ID, set completed=True, return updated Todo or None if not found
- [x] T022 [US3] Implement TodoCLI.handle_complete() in src/cli/menu.py: prompt for ID, validate numeric input, call service.mark_complete(), display success/error message per cli-interface.md
- [x] T023 [US3] Wire handle_complete() to menu choice 5 in TodoCLI.run() in src/cli/menu.py

**Checkpoint**: Users can track progress by completing todos. P2 story functional.

---

## Phase 6: User Story 4 - Update Todo Description (Priority: P3)

**Goal**: Enable users to update todo descriptions to correct mistakes or add details

**Independent Test**: Add a todo, update its description by ID, view todos, verify description changed

### Implementation for US4 (Update)

- [x] T024 [US4] Implement TodoService.update() method in src/services/todo_service.py: find todo by ID, validate new description, update description field, return updated Todo or None
- [x] T025 [US4] Implement TodoCLI.handle_update() in src/cli/menu.py: prompt for ID, validate, show current description, prompt for new description, validate, call service.update(), display success/error per cli-interface.md
- [x] T026 [US4] Wire handle_update() to menu choice 3 in TodoCLI.run() in src/cli/menu.py

**Checkpoint**: Users can correct todo descriptions. US4 functional.

---

## Phase 7: User Story 5 - Delete a Todo (Priority: P3)

**Goal**: Enable users to delete todos to remove irrelevant tasks

**Independent Test**: Add a todo, delete it by ID, view todos, verify it no longer appears

### Implementation for US5 (Delete)

- [x] T027 [US5] Implement TodoService.delete() method in src/services/todo_service.py: find todo by ID, remove from list, return True if deleted or False if not found
- [x] T028 [US5] Implement TodoCLI.handle_delete() in src/cli/menu.py: prompt for ID, validate numeric input, call service.delete(), display success/error message per cli-interface.md
- [x] T029 [US5] Wire handle_delete() to menu choice 4 in TodoCLI.run() in src/cli/menu.py

**Checkpoint**: All 5 CRUD operations functional. All user stories complete.

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Final improvements and validation

- [x] T030 [P] Add input validation helper functions in src/cli/menu.py: validate_description(), validate_id() for consistent error handling
- [x] T031 [P] Add "Press Enter to continue..." pause after each operation in src/cli/menu.py per cli-interface.md
- [x] T032 [P] Add description truncation handling (200 char limit with warning) in TodoCLI input methods
- [x] T033 Verify all menu text aliases work (add/ADD, view/VIEW/list/LIST, etc.) in src/cli/menu.py
- [x] T034 Run complete user flow validation per quickstart.md: add todo, view, mark complete, update, delete, exit
- [x] T035 Verify error handling: empty description, invalid ID, non-numeric input, not-found ID for all operations

**Checkpoint**: Application polished and ready for Phase II evolution.

---

## Dependencies & Execution Order

### Phase Dependencies

```
Phase 1: Setup
    ↓
Phase 2: Foundational (BLOCKS all user stories)
    ↓
Phase 3: US1+US2 (Add/View) ← MVP
    ↓
Phase 4: US6 (Exit) ← Complete P1 stories
    ↓
Phase 5: US3 (Complete) ← P2 story
    ↓
Phase 6: US4 (Update) ← P3 story (can parallel with Phase 7)
Phase 7: US5 (Delete) ← P3 story (can parallel with Phase 6)
    ↓
Phase 8: Polish
```

### User Story Dependencies

| Story | Depends On | Can Parallel With |
|-------|------------|-------------------|
| US1 (Add) | Foundational | US2 |
| US2 (View) | Foundational | US1 |
| US3 (Complete) | US1, US2 (needs todos to exist) | - |
| US4 (Update) | US1, US2 | US5 |
| US5 (Delete) | US1, US2 | US4 |
| US6 (Exit) | Foundational | US1, US2 |

### Within Each Phase

- Setup tasks T003-T007 can run in parallel (different files)
- US1 and US2 share Phase 3 as they're tightly coupled (can't view without add, can't verify add without view)
- US4 and US5 can be developed in parallel (different service methods, different CLI handlers)

---

## Parallel Execution Examples

### Phase 1 Parallel Tasks

```bash
# These can run simultaneously (different files):
T003: Create src/__init__.py
T004: Create src/models/__init__.py
T005: Create src/services/__init__.py
T006: Create src/cli/__init__.py
T007: Create tests/__init__.py
```

### Phase 6 & 7 Parallel Tasks

```bash
# US4 and US5 can be developed in parallel:
Developer A: T024, T025, T026 (Update flow)
Developer B: T027, T028, T029 (Delete flow)
```

### Phase 8 Parallel Tasks

```bash
# Polish tasks on different concerns:
T030: Validation helpers
T031: Continue prompts
T032: Truncation handling
```

---

## Implementation Strategy

### MVP First (Phase 1-4)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational
3. Complete Phase 3: US1+US2 (Add/View)
4. Complete Phase 4: US6 (Exit)
5. **STOP and VALIDATE**: Run quickstart.md flow with add/view/exit
6. **MVP DELIVERED**: Users can add todos, view them, and exit

### Incremental Delivery

| Increment | Phases | Capability |
|-----------|--------|------------|
| MVP | 1-4 | Add, View, Exit |
| +Complete | 5 | Mark todos done |
| +Update | 6 | Edit descriptions |
| +Delete | 7 | Remove todos |
| Final | 8 | Polished experience |

### Single Developer Flow

1. Phase 1 → Phase 2 → Phase 3 → Phase 4 (MVP checkpoint)
2. Phase 5 → Phase 6 → Phase 7 (can do 6+7 in any order)
3. Phase 8 (polish)

---

## Notes

- All tasks include exact file paths from plan.md
- Tasks are sized for ~15-30 minutes each
- Each phase has a checkpoint for verification
- No test tasks included (not requested in spec)
- Commit after each phase completion recommended
- US1+US2 combined in Phase 3 because they're mutually dependent for verification
