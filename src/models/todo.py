"""Todo model - Represents a single task item."""

from dataclasses import dataclass


@dataclass
class Todo:
    """
    Represents a single todo item.

    Attributes:
        id: Unique numeric identifier assigned sequentially
        description: Text describing the task (1-200 characters)
        completed: Boolean status indicating whether the task is done
    """
    id: int
    description: str
    completed: bool = False
