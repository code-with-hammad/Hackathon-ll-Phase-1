"""
Task class representing a single todo item.

This module contains the Task class which represents a single todo item
with id, title, description, completion status, priority, tags, due_date, and recurrence.
"""

import datetime
from datetime import timedelta
from typing import Union


class Task:
    """
    Represents a single todo item.

    Attributes:
        id (int): Auto-incrementing unique identifier for the task
        title (str): The title of the task (required)
        description (str): Optional description of the task (default: empty string)
        complete (bool): Completion status of the task (default: False)
        priority (str): Priority level of the task ('high', 'medium', 'low', default: 'medium')
        tags (list[str]): List of tags associated with the task (default: empty list)
        due_date (str, optional): Due date in 'YYYY-MM-DD' format (default: None)
        recurrence (str): Recurrence pattern ('none', 'daily', 'weekly', 'monthly', default: 'none')
    """

    def __init__(self, task_id: int, title: str, description: str = "", complete: bool = False,
                 priority: str = "medium", tags: list = None, due_date: str = None,
                 recurrence: str = "none"):
        """
        Initialize a new Task instance.

        Args:
            task_id (int): The unique identifier for the task
            title (str): The title of the task
            description (str, optional): The description of the task. Defaults to "".
            complete (bool, optional): The completion status of the task. Defaults to False.
            priority (str, optional): The priority level of the task. Defaults to 'medium'.
            tags (list, optional): The list of tags for the task. Defaults to empty list.
            due_date (str, optional): The due date in 'YYYY-MM-DD' format. Defaults to None.
            recurrence (str, optional): The recurrence pattern. Defaults to 'none'.

        Raises:
            ValueError: If title is empty or not a string, or if priority/recurrence is invalid
        """
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Task title must be a non-empty string")

        if priority not in ['high', 'medium', 'low']:
            raise ValueError("Task priority must be one of: 'high', 'medium', 'low'")

        if recurrence not in ['none', 'daily', 'weekly', 'monthly']:
            raise ValueError("Task recurrence must be one of: 'none', 'daily', 'weekly', 'monthly'")

        if due_date is not None:
            self.validate_date_format(due_date)

        self.id = task_id
        self.title = title.strip()
        self.description = description.strip() if description else ""
        self.complete = complete
        self.priority = priority
        self.tags = tags if tags is not None else []
        self.due_date = due_date
        self.recurrence = recurrence
    
    def __str__(self):
        """
        Return a string representation of the task.

        Returns:
            str: String representation with completion status indicator
        """
        status = "[x]" if self.complete else "[ ]"
        tags_str = " ".join([f"#{tag}" for tag in self.tags]) if self.tags else ""

        # Format due date if present
        due_date_str = f" Due: {self.due_date}" if self.due_date else ""

        # Format recurrence if not 'none'
        recurrence_str = f" [{self.recurrence}]" if self.recurrence != 'none' else ""

        # Check if task is overdue
        overdue_indicator = ""
        if self.is_overdue():
            overdue_indicator = " **OVERDUE**"

        if tags_str:
            return f"{status} {self.id}. ({self.priority}) {self.title} - {self.description}{due_date_str} {tags_str}{recurrence_str}{overdue_indicator}"
        else:
            return f"{status} {self.id}. ({self.priority}) {self.title} - {self.description}{due_date_str}{recurrence_str}{overdue_indicator}"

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
            "complete": self.complete,
            "priority": self.priority,
            "tags": self.tags,
            "due_date": self.due_date,
            "recurrence": self.recurrence
        }

    @staticmethod
    def validate_date_format(date_str: str) -> bool:
        """
        Validate that the date string is in the correct format (YYYY-MM-DD).

        Args:
            date_str (str): The date string to validate

        Returns:
            bool: True if the date format is valid, raises ValueError otherwise
        """
        try:
            datetime.datetime.strptime(date_str, '%Y-%m-%d')
            return True
        except ValueError:
            raise ValueError(f"Invalid date format: {date_str}. Expected format: YYYY-MM-DD")

    def is_overdue(self) -> bool:
        """
        Check if the task is overdue (due date is in the past and not complete).

        Returns:
            bool: True if the task is overdue, False otherwise
        """
        if self.due_date is None or self.complete:
            return False

        try:
            due_date_obj = datetime.datetime.strptime(self.due_date, '%Y-%m-%d').date()
            today = datetime.date.today()
            return due_date_obj < today
        except ValueError:
            # If the date format is invalid, the task is not overdue
            return False

    def get_next_due_date(self) -> str:
        """
        Calculate the next due date based on the recurrence pattern.

        Returns:
            str: The next due date in 'YYYY-MM-DD' format
        """
        if self.due_date is None or self.recurrence == 'none':
            return None

        try:
            current_date = datetime.datetime.strptime(self.due_date, '%Y-%m-%d').date()

            if self.recurrence == 'daily':
                next_date = current_date + datetime.timedelta(days=1)
            elif self.recurrence == 'weekly':
                next_date = current_date + datetime.timedelta(weeks=1)
            elif self.recurrence == 'monthly':
                # For monthly recurrence, add 1 month to the current date
                # Handle month overflow (e.g., Jan 31 + 1 month = Feb 28/29)
                next_month = current_date.month + 1
                next_year = current_date.year
                if next_month > 12:
                    next_month = 1
                    next_year += 1

                # Handle day overflow (e.g., Jan 31 -> Feb 31 doesn't exist)
                max_day = self._get_max_day_for_month(next_year, next_month)
                next_day = min(current_date.day, max_day)

                next_date = current_date.replace(year=next_year, month=next_month, day=next_day)
            else:
                # This shouldn't happen due to validation, but just in case
                return self.due_date

            return next_date.strftime('%Y-%m-%d')
        except ValueError:
            # If the date format is invalid, return the original due date
            return self.due_date

    @staticmethod
    def _get_max_day_for_month(year: int, month: int) -> int:
        """
        Get the maximum number of days for a given month and year.

        Args:
            year (int): The year
            month (int): The month (1-12)

        Returns:
            int: The maximum number of days in the month
        """
        if month in [1, 3, 5, 7, 8, 10, 12]:
            return 31
        elif month in [4, 6, 9, 11]:
            return 30
        elif month == 2:
            # February - check for leap year
            if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
                return 29
            else:
                return 28
        else:
            return 30  # Default fallback