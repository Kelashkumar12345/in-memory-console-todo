# Service Interface Contract: TodoService

**Feature**: 001-console-todo-app
**Date**: 2026-01-02
**Version**: 1.0.0

## Overview

This document defines the contract for the `TodoService` class, which provides all business logic for todo management. The CLI layer depends on this interface.

## Interface Definition

```python
from dataclasses import dataclass
from typing import Optional

@dataclass
class Todo:
    """Represents a single todo item."""
    id: int
    description: str
    completed: bool = False


class TodoService:
    """
    Service layer for todo management.
    Handles all CRUD operations on in-memory todo storage.
    """

    def add(self, description: str) -> Todo:
        """
        Create a new todo with the given description.

        Args:
            description: The task description (1-200 chars, non-empty)

        Returns:
            The newly created Todo with assigned ID

        Raises:
            ValueError: If description is empty or exceeds 200 characters
        """
        ...

    def get_all(self) -> list[Todo]:
        """
        Retrieve all todos.

        Returns:
            List of all todos (may be empty)
        """
        ...

    def get_by_id(self, todo_id: int) -> Optional[Todo]:
        """
        Find a todo by its ID.

        Args:
            todo_id: The ID to search for

        Returns:
            The Todo if found, None otherwise
        """
        ...

    def update(self, todo_id: int, description: str) -> Optional[Todo]:
        """
        Update a todo's description.

        Args:
            todo_id: The ID of the todo to update
            description: The new description (1-200 chars, non-empty)

        Returns:
            The updated Todo if found, None if not found

        Raises:
            ValueError: If description is empty or exceeds 200 characters
        """
        ...

    def delete(self, todo_id: int) -> bool:
        """
        Delete a todo by ID.

        Args:
            todo_id: The ID of the todo to delete

        Returns:
            True if deleted, False if not found
        """
        ...

    def mark_complete(self, todo_id: int) -> Optional[Todo]:
        """
        Mark a todo as complete.

        Args:
            todo_id: The ID of the todo to complete

        Returns:
            The updated Todo if found, None if not found
        """
        ...
```

## Contract Details

### Method: `add(description: str) -> Todo`

| Aspect | Specification |
|--------|---------------|
| **Preconditions** | `description` is a non-empty string after stripping whitespace |
| **Postconditions** | New todo exists in storage with unique ID |
| **Invariants** | ID counter increases by 1; no other todos modified |
| **Error Conditions** | Empty description → `ValueError` |
| **Side Effects** | Modifies internal todo list and ID counter |

### Method: `get_all() -> list[Todo]`

| Aspect | Specification |
|--------|---------------|
| **Preconditions** | None |
| **Postconditions** | Returns copy/reference of all todos |
| **Invariants** | No modification to storage |
| **Error Conditions** | None (empty list is valid) |
| **Side Effects** | None |

### Method: `get_by_id(todo_id: int) -> Optional[Todo]`

| Aspect | Specification |
|--------|---------------|
| **Preconditions** | `todo_id` is a positive integer |
| **Postconditions** | Returns matching todo or None |
| **Invariants** | No modification to storage |
| **Error Conditions** | None (None return for not found) |
| **Side Effects** | None |

### Method: `update(todo_id: int, description: str) -> Optional[Todo]`

| Aspect | Specification |
|--------|---------------|
| **Preconditions** | `todo_id` exists; `description` is valid |
| **Postconditions** | Todo's description is updated |
| **Invariants** | Only target todo modified; ID unchanged |
| **Error Conditions** | Empty description → `ValueError`; Not found → returns None |
| **Side Effects** | Modifies target todo in storage |

### Method: `delete(todo_id: int) -> bool`

| Aspect | Specification |
|--------|---------------|
| **Preconditions** | `todo_id` is a positive integer |
| **Postconditions** | Todo removed from storage if existed |
| **Invariants** | Other todos unchanged; ID not reused |
| **Error Conditions** | None (False return for not found) |
| **Side Effects** | Removes todo from storage |

### Method: `mark_complete(todo_id: int) -> Optional[Todo]`

| Aspect | Specification |
|--------|---------------|
| **Preconditions** | `todo_id` exists |
| **Postconditions** | Todo's `completed` is True |
| **Invariants** | Only target todo modified |
| **Error Conditions** | Not found → returns None |
| **Side Effects** | Modifies target todo in storage |

## Usage Example

```python
service = TodoService()

# Add todos
todo1 = service.add("Buy groceries")
todo2 = service.add("Call mom")

# View all
todos = service.get_all()  # [todo1, todo2]

# Update
service.update(todo1.id, "Buy groceries and milk")

# Mark complete
service.mark_complete(todo2.id)

# Delete
service.delete(todo1.id)
```

## Evolution Notes

This interface is designed to remain stable through Phase II:
- Method signatures unchanged
- Return types unchanged
- Only internal implementation changes (list → database)
- Phase II may add async variants (`async def add(...)`)
