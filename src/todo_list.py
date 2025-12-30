"""
TodoList class representing a collection of tasks.

This module contains the TodoList class which manages a collection
of Task objects with methods for adding, viewing, updating, deleting,
and marking tasks.
"""

from models.task import Task


class TodoList:
    """
    Represents a collection of tasks with methods for managing them.
    
    Attributes:
        tasks (list): A list of Task objects
        next_id (int): The next ID to assign to a new task
    """
    
    def __init__(self):
        """
        Initialize a new TodoList instance.
        """
        self.tasks = []
        self.next_id = 1
    
    def add_task(self, title: str, description: str = "") -> int:
        """
        Create a new task with the given title and description, assigns it 
        the next available ID, adds it to the list, and returns the ID.
        
        Args:
            title (str): The title of the task
            description (str, optional): The description of the task. Defaults to "".
        
        Returns:
            int: The ID of the newly created task
        """
        task = Task(self.next_id, title, description)
        self.tasks.append(task)
        task_id = self.next_id
        self.next_id += 1
        return task_id
    
    def get_task(self, task_id: int) -> Task:
        """
        Retrieve a task by its ID.
        
        Args:
            task_id (int): The ID of the task to retrieve
        
        Returns:
            Task: The task with the specified ID, or None if not found
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def get_all_tasks(self) -> list:
        """
        Return all tasks in the list.
        
        Returns:
            list: A list of all Task objects
        """
        return self.tasks.copy()
    
    def update_task(self, task_id: int, field: str, value: any) -> bool:
        """
        Update a specific field of a task by ID.
        
        Args:
            task_id (int): The ID of the task to update
            field (str): The field to update ('title', 'description', or 'complete')
            value (any): The new value for the field
        
        Returns:
            bool: True if the update was successful, False otherwise
        """
        valid_fields = {'title', 'description', 'complete'}
        if field not in valid_fields:
            return False
        
        task = self.get_task(task_id)
        if task is None:
            return False
        
        try:
            if field == 'title':
                setattr(task, field, str(value).strip())
            elif field == 'description':
                setattr(task, field, str(value).strip() if value else "")
            else:  # field == 'complete'
                setattr(task, field, bool(value))
            return True
        except (TypeError, ValueError):
            return False
    
    def delete_task(self, task_id: int) -> bool:
        """
        Remove a task by ID from the list.
        
        Args:
            task_id (int): The ID of the task to remove
        
        Returns:
            bool: True if the deletion was successful, False otherwise
        """
        task = self.get_task(task_id)
        if task is None:
            return False
        
        self.tasks.remove(task)
        return True
    
    def mark_task(self, task_id: int) -> bool:
        """
        Toggle the completion status of a task by ID.
        
        Args:
            task_id (int): The ID of the task to mark
        
        Returns:
            bool: True if the marking was successful, False otherwise
        """
        task = self.get_task(task_id)
        if task is None:
            return False
        
        task.complete = not task.complete
        return True