"""TodoService - Business logic for todo management."""

from typing import Optional

from ..models.todo import Todo


class TodoService:
    """
    Service layer for todo management.
    Handles all CRUD operations on in-memory todo storage.
    """

    def __init__(self) -> None:
        """Initialize the service with empty storage."""
        self._todos: list[Todo] = []
        self._next_id: int = 1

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
        # Validate description
        stripped = description.strip()
        if not stripped:
            raise ValueError("Description cannot be empty")
        if len(stripped) > 200:
            raise ValueError("Description must be 200 characters or less")

        # Create and store the todo
        todo = Todo(id=self._next_id, description=stripped)
        self._todos.append(todo)
        self._next_id += 1
        return todo

    def get_all(self) -> list[Todo]:
        """
        Retrieve all todos.

        Returns:
            List of all todos (may be empty)
        """
        return self._todos.copy()

    def get_by_id(self, todo_id: int) -> Optional[Todo]:
        """
        Find a todo by its ID.

        Args:
            todo_id: The ID to search for

        Returns:
            The Todo if found, None otherwise
        """
        for todo in self._todos:
            if todo.id == todo_id:
                return todo
        return None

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
        # Validate description first
        stripped = description.strip()
        if not stripped:
            raise ValueError("Description cannot be empty")
        if len(stripped) > 200:
            raise ValueError("Description must be 200 characters or less")

        # Find and update the todo
        todo = self.get_by_id(todo_id)
        if todo is None:
            return None

        todo.description = stripped
        return todo

    def delete(self, todo_id: int) -> bool:
        """
        Delete a todo by ID.

        Args:
            todo_id: The ID of the todo to delete

        Returns:
            True if deleted, False if not found
        """
        for i, todo in enumerate(self._todos):
            if todo.id == todo_id:
                self._todos.pop(i)
                return True
        return False

    def mark_complete(self, todo_id: int) -> Optional[Todo]:
        """
        Mark a todo as complete.

        Args:
            todo_id: The ID of the todo to complete

        Returns:
            The updated Todo if found, None if not found
        """
        todo = self.get_by_id(todo_id)
        if todo is None:
            return None

        todo.completed = True
        return todo
