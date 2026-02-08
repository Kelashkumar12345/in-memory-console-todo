"""Integration tests for main.py - validates the full application flow."""

import io
import sys
from unittest.mock import patch

from src.main import main


class TestMainIntegration:
    """Integration tests for the main application."""

    def test_add_view_exit_flow(self):
        """Test basic flow: add a todo, view it, then exit."""
        # Simulate user input: add todo, view todos, exit
        user_inputs = [
            "1",              # Select Add Todo
            "Buy groceries",  # Enter description
            "",               # Press Enter to continue
            "2",              # Select View Todos
            "",               # Press Enter to continue
            "6",              # Select Exit
        ]

        with patch("builtins.input", side_effect=user_inputs):
            with patch("sys.stdout", new_callable=io.StringIO) as mock_stdout:
                main()
                output = mock_stdout.getvalue()

        # Verify todo was added
        assert "Todo added successfully" in output
        assert "ID: 1" in output

        # Verify todo appears in view
        assert "Buy groceries" in output

        # Verify exit message
        assert "Goodbye" in output

    def test_mark_complete_flow(self):
        """Test marking a todo as complete."""
        user_inputs = [
            "1",              # Add todo
            "Test task",
            "",
            "5",              # Mark complete
            "1",              # ID to complete
            "",
            "2",              # View to verify
            "",
            "6",              # Exit
        ]

        with patch("builtins.input", side_effect=user_inputs):
            with patch("sys.stdout", new_callable=io.StringIO) as mock_stdout:
                main()
                output = mock_stdout.getvalue()

        assert "marked as complete" in output
        assert "[✓]" in output

    def test_update_todo_flow(self):
        """Test updating a todo description."""
        user_inputs = [
            "1",              # Add todo
            "Original",
            "",
            "3",              # Update
            "1",              # ID to update
            "Updated description",
            "",
            "2",              # View to verify
            "",
            "6",              # Exit
        ]

        with patch("builtins.input", side_effect=user_inputs):
            with patch("sys.stdout", new_callable=io.StringIO) as mock_stdout:
                main()
                output = mock_stdout.getvalue()

        assert "Todo updated successfully" in output
        assert "Updated description" in output

    def test_delete_todo_flow(self):
        """Test deleting a todo."""
        user_inputs = [
            "1",              # Add todo
            "To delete",
            "",
            "4",              # Delete
            "1",              # ID to delete
            "",
            "2",              # View to verify empty
            "",
            "6",              # Exit
        ]

        with patch("builtins.input", side_effect=user_inputs):
            with patch("sys.stdout", new_callable=io.StringIO) as mock_stdout:
                main()
                output = mock_stdout.getvalue()

        assert "Todo deleted successfully" in output
        assert "No todos yet" in output

    def test_invalid_id_handling(self):
        """Test error handling for invalid ID input."""
        user_inputs = [
            "5",              # Mark complete (no todos exist)
            "abc",            # Invalid ID
            "",
            "5",              # Try again
            "99",             # Non-existent ID
            "",
            "6",              # Exit
        ]

        with patch("builtins.input", side_effect=user_inputs):
            with patch("sys.stdout", new_callable=io.StringIO) as mock_stdout:
                main()
                output = mock_stdout.getvalue()

        assert "valid number" in output
        assert "not found" in output

    def test_empty_description_handling(self):
        """Test error handling for empty description."""
        user_inputs = [
            "1",              # Add todo
            "",               # Empty description
            "",
            "1",              # Try again
            "Valid todo",
            "",
            "6",              # Exit
        ]

        with patch("builtins.input", side_effect=user_inputs):
            with patch("sys.stdout", new_callable=io.StringIO) as mock_stdout:
                main()
                output = mock_stdout.getvalue()

        assert "cannot be empty" in output
        assert "Todo added successfully" in output

    def test_menu_text_aliases(self):
        """Test that menu text aliases work (add, view, exit, etc.)."""
        user_inputs = [
            "add",            # Text alias for 1
            "Test with alias",
            "",
            "view",           # Text alias for 2
            "",
            "exit",           # Text alias for 6
        ]

        with patch("builtins.input", side_effect=user_inputs):
            with patch("sys.stdout", new_callable=io.StringIO) as mock_stdout:
                main()
                output = mock_stdout.getvalue()

        assert "Todo added successfully" in output
        assert "Test with alias" in output
        assert "Goodbye" in output

    def test_invalid_menu_choice(self):
        """Test handling of invalid menu choice."""
        user_inputs = [
            "99",             # Invalid choice
            "",
            "invalid",        # Invalid text
            "",
            "6",              # Exit
        ]

        with patch("builtins.input", side_effect=user_inputs):
            with patch("sys.stdout", new_callable=io.StringIO) as mock_stdout:
                main()
                output = mock_stdout.getvalue()

        assert "Invalid choice" in output
