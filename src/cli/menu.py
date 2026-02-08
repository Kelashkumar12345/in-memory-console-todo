"""TodoCLI - Command-line interface for todo management."""

from src.services.todo_service import TodoService


class TodoCLI:
    """Command-line interface for todo management."""

    # Menu option mappings (case-insensitive)
    MENU_ADD = {"1", "add"}
    MENU_VIEW = {"2", "view", "list"}
    MENU_UPDATE = {"3", "update", "edit"}
    MENU_DELETE = {"4", "delete", "remove"}
    MENU_COMPLETE = {"5", "complete", "done"}
    MENU_EXIT = {"6", "exit", "quit", "q"}

    def __init__(self, service: TodoService) -> None:
        """
        Initialize CLI with a TodoService instance.

        Args:
            service: The TodoService to use for todo operations
        """
        self._service = service
        self._running = True

    def run(self) -> None:
        """
        Start the main menu loop.
        Continues until user selects Exit.
        """
        self._running = True
        while self._running:
            self.display_menu()
            choice = self.get_choice()
            self._handle_choice(choice)

    def display_menu(self) -> None:
        """Display the main menu options."""
        print()
        print("=" * 40)
        print("         TODO APPLICATION")
        print("=" * 40)
        print()
        print("1. Add Todo")
        print("2. View Todos")
        print("3. Update Todo")
        print("4. Delete Todo")
        print("5. Mark Complete")
        print("6. Exit")
        print()

    def get_choice(self) -> str:
        """
        Get and validate user menu choice.

        Returns:
            Normalized lowercase choice string
        """
        choice = input("Enter your choice (1-6): ").strip().lower()
        return choice

    def _handle_choice(self, choice: str) -> None:
        """
        Dispatch to the appropriate handler based on user choice.

        Args:
            choice: The normalized user choice
        """
        if choice in self.MENU_ADD:
            self.handle_add()
        elif choice in self.MENU_VIEW:
            self.handle_view()
        elif choice in self.MENU_UPDATE:
            self.handle_update()
        elif choice in self.MENU_DELETE:
            self.handle_delete()
        elif choice in self.MENU_COMPLETE:
            self.handle_complete()
        elif choice in self.MENU_EXIT:
            self._handle_exit()
        else:
            print("\n✗ Invalid choice. Please enter a number between 1 and 6.")
            self._pause()

    def _handle_exit(self) -> None:
        """Handle the exit flow."""
        print()
        print("=" * 40)
        print("  Thank you for using Todo App!")
        print("  Goodbye!")
        print("=" * 40)
        self._running = False

    def handle_add(self) -> None:
        """Handle the Add Todo flow."""
        print()
        description = input("Enter todo description: ")

        try:
            todo = self._service.add(description)
            print(f"\n✓ Todo added successfully! (ID: {todo.id})")
        except ValueError as e:
            print(f"\n✗ {e}. Please try again.")

        self._pause()

    def handle_view(self) -> None:
        """Handle the View Todos flow."""
        print()
        print("=" * 40)
        print("            YOUR TODOS")
        print("=" * 40)
        print()

        todos = self._service.get_all()

        if not todos:
            print("No todos yet. Add one to get started!")
        else:
            print(f"{'ID':<4} | {'Status':<12} | Description")
            print("-" * 4 + "-|-" + "-" * 12 + "-|-" + "-" * 20)

            completed_count = 0
            for todo in todos:
                status = "[✓]" if todo.completed else "[ ]"
                if todo.completed:
                    completed_count += 1
                # Truncate long descriptions for display
                desc = todo.description[:50] + "..." if len(todo.description) > 50 else todo.description
                print(f"{todo.id:<4} | {status:<12} | {desc}")

            pending_count = len(todos) - completed_count
            print()
            print(f"Total: {len(todos)} todos ({completed_count} completed, {pending_count} pending)")

        print()
        self._pause()

    def handle_update(self) -> None:
        """Handle the Update Todo flow."""
        print()
        id_input = input("Enter todo ID to update: ").strip()

        # Validate ID input
        if not id_input.isdigit():
            print("\n✗ Please enter a valid number.")
            self._pause()
            return

        todo_id = int(id_input)
        todo = self._service.get_by_id(todo_id)

        if todo is None:
            print(f"\n✗ Todo with ID {todo_id} not found.")
            self._pause()
            return

        print(f"Current description: {todo.description}")
        new_description = input("Enter new description: ")

        try:
            self._service.update(todo_id, new_description)
            print("\n✓ Todo updated successfully!")
        except ValueError as e:
            print(f"\n✗ {e}. Please try again.")

        self._pause()

    def handle_delete(self) -> None:
        """Handle the Delete Todo flow."""
        print()
        id_input = input("Enter todo ID to delete: ").strip()

        # Validate ID input
        if not id_input.isdigit():
            print("\n✗ Please enter a valid number.")
            self._pause()
            return

        todo_id = int(id_input)
        deleted = self._service.delete(todo_id)

        if deleted:
            print("\n✓ Todo deleted successfully!")
        else:
            print(f"\n✗ Todo with ID {todo_id} not found.")

        self._pause()

    def handle_complete(self) -> None:
        """Handle the Mark Complete flow."""
        print()
        id_input = input("Enter todo ID to mark complete: ").strip()

        # Validate ID input
        if not id_input.isdigit():
            print("\n✗ Please enter a valid number.")
            self._pause()
            return

        todo_id = int(id_input)
        todo = self._service.mark_complete(todo_id)

        if todo is not None:
            print("\n✓ Todo marked as complete!")
        else:
            print(f"\n✗ Todo with ID {todo_id} not found.")

        self._pause()

    def _pause(self) -> None:
        """Pause for user acknowledgment."""
        input("\nPress Enter to continue...")
