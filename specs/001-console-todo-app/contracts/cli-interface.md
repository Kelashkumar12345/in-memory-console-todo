# CLI Interface Contract: Menu System

**Feature**: 001-console-todo-app
**Date**: 2026-01-02
**Version**: 1.0.0

## Overview

This document defines the contract for the CLI menu system, including input/output formats, menu structure, and error handling behavior.

## Menu Structure

### Main Menu Display

```
========================================
         TODO APPLICATION
========================================

1. Add Todo
2. View Todos
3. Update Todo
4. Delete Todo
5. Mark Complete
6. Exit

Enter your choice (1-6): _
```

### Menu Options

| Option | Input Accepts | Action |
|--------|--------------|--------|
| 1 | `1`, `add`, `ADD` | Navigate to Add Todo flow |
| 2 | `2`, `view`, `VIEW`, `list`, `LIST` | Navigate to View Todos flow |
| 3 | `3`, `update`, `UPDATE`, `edit`, `EDIT` | Navigate to Update Todo flow |
| 4 | `4`, `delete`, `DELETE`, `remove`, `REMOVE` | Navigate to Delete Todo flow |
| 5 | `5`, `complete`, `COMPLETE`, `done`, `DONE` | Navigate to Mark Complete flow |
| 6 | `6`, `exit`, `EXIT`, `quit`, `QUIT`, `q`, `Q` | Exit application |

**Invalid Input Response**:
```
Invalid choice. Please enter a number between 1 and 6.
```

## Operation Flows

### 1. Add Todo Flow

```
Enter todo description: _
```

**Success Response**:
```
✓ Todo added successfully! (ID: 1)
```

**Error Responses**:
```
✗ Description cannot be empty. Please try again.
```
```
✗ Description must be 200 characters or less. Please try again.
```

### 2. View Todos Flow

**With Todos**:
```
========================================
            YOUR TODOS
========================================

ID  | Status      | Description
----|-------------|--------------------
1   | [ ]         | Buy groceries
2   | [✓]         | Call mom
3   | [ ]         | Finish project

Total: 3 todos (1 completed, 2 pending)
```

**Empty List**:
```
========================================
            YOUR TODOS
========================================

No todos yet. Add one to get started!
```

### 3. Update Todo Flow

```
Enter todo ID to update: _
```

**If found**:
```
Current description: Buy groceries
Enter new description: _
```

**Success Response**:
```
✓ Todo updated successfully!
```

**Error Responses**:
```
✗ Todo with ID 99 not found.
```
```
✗ Please enter a valid number.
```
```
✗ Description cannot be empty. Please try again.
```

### 4. Delete Todo Flow

```
Enter todo ID to delete: _
```

**Success Response**:
```
✓ Todo deleted successfully!
```

**Error Responses**:
```
✗ Todo with ID 99 not found.
```
```
✗ Please enter a valid number.
```

### 5. Mark Complete Flow

```
Enter todo ID to mark complete: _
```

**Success Response**:
```
✓ Todo marked as complete!
```

**Error Responses**:
```
✗ Todo with ID 99 not found.
```
```
✗ Please enter a valid number.
```

### 6. Exit Flow

```
========================================
  Thank you for using Todo App!
  Goodbye! 👋
========================================
```

## Input Validation

### Text Input (Description)

| Validation | Rule | Error Message |
|------------|------|---------------|
| Empty | `len(input.strip()) == 0` | "Description cannot be empty. Please try again." |
| Too Long | `len(input) > 200` | "Description must be 200 characters or less. Please try again." |
| Whitespace Only | `input.strip() == ""` | "Description cannot be empty. Please try again." |

### Numeric Input (ID)

| Validation | Rule | Error Message |
|------------|------|---------------|
| Non-numeric | `not input.isdigit()` | "Please enter a valid number." |
| Not Found | `id not in todos` | "Todo with ID {id} not found." |

## Display Formatting

### Status Indicators

| Status | Display |
|--------|---------|
| Incomplete | `[ ]` |
| Complete | `[✓]` |

### Column Widths

| Column | Width | Alignment |
|--------|-------|-----------|
| ID | 4 chars | Left |
| Status | 12 chars | Left |
| Description | Remaining | Left, truncate at terminal width |

## Navigation

After every operation:
1. Display result (success or error)
2. Pause for user acknowledgment (press Enter to continue)
3. Return to main menu

**Continue Prompt**:
```
Press Enter to continue...
```

## CLI Module Interface

```python
class TodoCLI:
    """Command-line interface for todo management."""

    def __init__(self, service: TodoService):
        """Initialize CLI with a TodoService instance."""
        ...

    def run(self) -> None:
        """
        Start the main menu loop.
        Continues until user selects Exit.
        """
        ...

    def display_menu(self) -> None:
        """Display the main menu options."""
        ...

    def get_choice(self) -> str:
        """Get and validate user menu choice."""
        ...

    def handle_add(self) -> None:
        """Handle the Add Todo flow."""
        ...

    def handle_view(self) -> None:
        """Handle the View Todos flow."""
        ...

    def handle_update(self) -> None:
        """Handle the Update Todo flow."""
        ...

    def handle_delete(self) -> None:
        """Handle the Delete Todo flow."""
        ...

    def handle_complete(self) -> None:
        """Handle the Mark Complete flow."""
        ...
```

## Evolution Notes

- Phase II will add web UI; CLI remains for admin/testing
- Menu structure may add options (search, filter) in future phases
- Error messages should remain consistent across interfaces
