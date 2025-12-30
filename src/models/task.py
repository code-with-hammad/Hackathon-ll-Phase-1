"""
Task class representing a single todo item.

This module contains the Task class which represents a single todo item
with id, title, description, and completion status.
"""

class Task:
    """
    Represents a single todo item.
    
    Attributes:
        id (int): Auto-incrementing unique identifier for the task
        title (str): The title of the task (required)
        description (str): Optional description of the task (default: empty string)
        complete (bool): Completion status of the task (default: False)
    """
    
    def __init__(self, task_id: int, title: str, description: str = "", complete: bool = False):
        """
        Initialize a new Task instance.
        
        Args:
            task_id (int): The unique identifier for the task
            title (str): The title of the task
            description (str, optional): The description of the task. Defaults to "".
            complete (bool, optional): The completion status of the task. Defaults to False.
        
        Raises:
            ValueError: If title is empty or not a string
        """
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Task title must be a non-empty string")
        
        self.id = task_id
        self.title = title.strip()
        self.description = description.strip() if description else ""
        self.complete = complete
    
    def __str__(self):
        """
        Return a string representation of the task.
        
        Returns:
            str: String representation with completion status indicator
        """
        status = "[x]" if self.complete else "[ ]"
        return f"{status} {self.id}. {self.title} - {self.description}"
    
    def to_dict(self):
        """
        Convert the task to a dictionary representation.
        
        Returns:
            dict: Dictionary representation of the task
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "complete": self.complete
        }