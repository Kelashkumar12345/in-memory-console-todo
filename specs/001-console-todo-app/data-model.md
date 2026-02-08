# Data Model: In-Memory Console Todo Application (Phase I)

**Feature**: 001-console-todo-app
**Date**: 2026-01-02
**Status**: Complete

## Entity Overview

Phase I has a single entity: **Todo**. The data model is intentionally minimal to support in-memory storage while providing a clear evolution path to Phase II's database-backed model.

## Entities

### Todo

Represents a single task item that a user wants to track.

| Attribute | Type | Constraints | Description |
|-----------|------|-------------|-------------|
| id | int | Required, Unique, Auto-generated | Sequential identifier starting from 1 |
| description | str | Required, 1-200 characters | User-provided task description |
| completed | bool | Required, Default: False | Completion status of the todo |

**Validation Rules**:
- `id`: Must be a positive integer; assigned by system, not user-provided
- `description`: Must be non-empty after stripping whitespace; max 200 characters
- `completed`: Boolean only; no partial completion states

**State Transitions**:
```
[Created] ──(mark_complete)──> [Completed]
    │                              │
    └──────(delete)────────────────┘
    │                              │
    └──────(update)────────────────┘ (description only)
```

**Business Rules**:
- A todo is created in the incomplete state
- Once marked complete, there is no "uncomplete" action in Phase I
- Deletion is permanent (no soft delete)
- Updates only modify the description, not the completion status

## Data Storage

### In-Memory Structure

```python
# TodoService maintains:
_todos: list[Todo]  # List of all todos
_next_id: int       # Counter for ID generation (starts at 1)
```

**Operations Complexity**:
| Operation | Time Complexity | Notes |
|-----------|-----------------|-------|
| Add | O(1) | Append to list |
| View All | O(n) | Return full list |
| Find by ID | O(n) | Linear search |
| Update | O(n) | Find + modify |
| Delete | O(n) | Find + remove |
| Mark Complete | O(n) | Find + modify |

**Rationale**: O(n) operations are acceptable for in-memory Phase I scope. Phase II will use database indexes for O(1) lookups.

## Evolution Path to Phase II

The data model is designed to evolve cleanly:

| Phase I | Phase II |
|---------|----------|
| `@dataclass Todo` | `SQLModel Todo(table=True)` |
| `list[Todo]` | PostgreSQL table |
| Sequential int ID | Database auto-increment |
| In-memory validation | SQLModel validators |

**Migration Notes**:
- The `Todo` dataclass will become a SQLModel class
- Attribute names and types remain identical
- Service layer interface unchanged; only storage implementation changes
- ID generation moves from module counter to database sequence

## Relationships

Phase I has no relationships (single entity). Future phases may introduce:
- Phase II: User → Todo (one-to-many)
- Phase III: Todo → Priority, Category (many-to-one)

## Sample Data

```python
# Example todos in memory
todos = [
    Todo(id=1, description="Buy groceries", completed=False),
    Todo(id=2, description="Call mom", completed=True),
    Todo(id=3, description="Finish project", completed=False),
]
```

## Validation Summary

| Field | Validation | Error Message |
|-------|------------|---------------|
| description (empty) | `len(desc.strip()) == 0` | "Description cannot be empty" |
| description (too long) | `len(desc) > 200` | "Description must be 200 characters or less" |
| id (not found) | `id not in [t.id for t in todos]` | "Todo with ID {id} not found" |
| id (invalid format) | `not str.isdigit()` | "Please enter a valid number" |
