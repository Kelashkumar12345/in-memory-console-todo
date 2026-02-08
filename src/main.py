"""Main entry point for the Todo Application."""

from src.services.todo_service import TodoService
from src.cli.menu import TodoCLI


def main() -> None:
    """Initialize and run the todo application."""
    service = TodoService()
    cli = TodoCLI(service)
    cli.run()


if __name__ == "__main__":
    main()
