"""Unit tests for TodoService."""

import pytest
from src.models.todo import Todo
from src.services.todo_service import TodoService


class TestTodoService:
    """Tests for the TodoService class."""

    def setup_method(self):
        """Create a fresh service for each test."""
        self.service = TodoService()

    # ===== ADD TESTS =====

    def test_add_creates_todo_with_correct_id(self):
        """Test that add() assigns sequential IDs starting from 1."""
        todo1 = self.service.add("First todo")
        todo2 = self.service.add("Second todo")

        assert todo1.id == 1
        assert todo2.id == 2

    def test_add_stores_description(self):
        """Test that add() stores the description correctly."""
        todo = self.service.add("Buy groceries")
        assert todo.description == "Buy groceries"

    def test_add_sets_completed_to_false(self):
        """Test that new todos are not completed."""
        todo = self.service.add("New task")
        assert todo.completed is False

    def test_add_strips_whitespace(self):
        """Test that add() strips leading/trailing whitespace."""
        todo = self.service.add("  trimmed  ")
        assert todo.description == "trimmed"

    def test_add_empty_description_raises_error(self):
        """Test that empty description raises ValueError."""
        with pytest.raises(ValueError, match="cannot be empty"):
            self.service.add("")

    def test_add_whitespace_only_raises_error(self):
        """Test that whitespace-only description raises ValueError."""
        with pytest.raises(ValueError, match="cannot be empty"):
            self.service.add("   ")

    def test_add_long_description_raises_error(self):
        """Test that description over 200 chars raises ValueError."""
        long_desc = "a" * 201
        with pytest.raises(ValueError, match="200 characters"):
            self.service.add(long_desc)

    def test_add_max_length_description_succeeds(self):
        """Test that exactly 200 char description works."""
        desc = "a" * 200
        todo = self.service.add(desc)
        assert len(todo.description) == 200

    # ===== GET_ALL TESTS =====

    def test_get_all_empty_returns_empty_list(self):
        """Test that get_all() returns empty list when no todos."""
        todos = self.service.get_all()
        assert todos == []

    def test_get_all_returns_all_todos(self):
        """Test that get_all() returns all added todos."""
        self.service.add("Todo 1")
        self.service.add("Todo 2")
        self.service.add("Todo 3")

        todos = self.service.get_all()
        assert len(todos) == 3

    def test_get_all_returns_copy(self):
        """Test that get_all() returns a copy, not the internal list."""
        self.service.add("Todo 1")
        todos = self.service.get_all()
        todos.clear()

        assert len(self.service.get_all()) == 1

    # ===== GET_BY_ID TESTS =====

    def test_get_by_id_returns_correct_todo(self):
        """Test that get_by_id() returns the correct todo."""
        self.service.add("First")
        todo2 = self.service.add("Second")
        self.service.add("Third")

        result = self.service.get_by_id(2)
        assert result == todo2

    def test_get_by_id_returns_none_for_nonexistent(self):
        """Test that get_by_id() returns None for non-existent ID."""
        self.service.add("Only one")
        result = self.service.get_by_id(99)
        assert result is None

    # ===== UPDATE TESTS =====

    def test_update_changes_description(self):
        """Test that update() changes the description."""
        todo = self.service.add("Original")
        self.service.update(todo.id, "Updated")

        assert todo.description == "Updated"

    def test_update_returns_updated_todo(self):
        """Test that update() returns the updated todo."""
        todo = self.service.add("Original")
        result = self.service.update(todo.id, "Updated")

        assert result is todo
        assert result.description == "Updated"

    def test_update_returns_none_for_nonexistent(self):
        """Test that update() returns None for non-existent ID."""
        result = self.service.update(99, "New description")
        assert result is None

    def test_update_empty_description_raises_error(self):
        """Test that update with empty description raises ValueError."""
        todo = self.service.add("Original")
        with pytest.raises(ValueError, match="cannot be empty"):
            self.service.update(todo.id, "")

    def test_update_preserves_completed_status(self):
        """Test that update() doesn't change completed status."""
        todo = self.service.add("Original")
        self.service.mark_complete(todo.id)
        self.service.update(todo.id, "Updated")

        assert todo.completed is True

    # ===== DELETE TESTS =====

    def test_delete_removes_todo(self):
        """Test that delete() removes the todo from the list."""
        todo = self.service.add("To be deleted")
        self.service.delete(todo.id)

        assert self.service.get_by_id(todo.id) is None

    def test_delete_returns_true_when_found(self):
        """Test that delete() returns True when todo exists."""
        todo = self.service.add("To be deleted")
        result = self.service.delete(todo.id)
        assert result is True

    def test_delete_returns_false_for_nonexistent(self):
        """Test that delete() returns False for non-existent ID."""
        result = self.service.delete(99)
        assert result is False

    def test_delete_does_not_affect_other_todos(self):
        """Test that delete() only removes the specified todo."""
        self.service.add("Keep 1")
        to_delete = self.service.add("Delete me")
        self.service.add("Keep 2")

        self.service.delete(to_delete.id)

        todos = self.service.get_all()
        assert len(todos) == 2
        descriptions = [t.description for t in todos]
        assert "Keep 1" in descriptions
        assert "Keep 2" in descriptions

    # ===== MARK_COMPLETE TESTS =====

    def test_mark_complete_sets_completed_to_true(self):
        """Test that mark_complete() sets completed to True."""
        todo = self.service.add("Incomplete")
        self.service.mark_complete(todo.id)

        assert todo.completed is True

    def test_mark_complete_returns_updated_todo(self):
        """Test that mark_complete() returns the updated todo."""
        todo = self.service.add("Incomplete")
        result = self.service.mark_complete(todo.id)

        assert result is todo
        assert result.completed is True

    def test_mark_complete_returns_none_for_nonexistent(self):
        """Test that mark_complete() returns None for non-existent ID."""
        result = self.service.mark_complete(99)
        assert result is None

    def test_mark_complete_already_complete_stays_complete(self):
        """Test that marking already complete todo stays complete."""
        todo = self.service.add("Task")
        self.service.mark_complete(todo.id)
        self.service.mark_complete(todo.id)  # Mark again

        assert todo.completed is True
