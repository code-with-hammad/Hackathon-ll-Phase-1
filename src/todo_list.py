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
    
    def add_task(self, title: str, description: str = "", priority: str = "medium", tags: list = None,
                 due_date: str = None, recurrence: str = "none") -> int:
        """
        Create a new task with the given title and description, assigns it
        the next available ID, adds it to the list, and returns the ID.

        Args:
            title (str): The title of the task
            description (str, optional): The description of the task. Defaults to "".
            priority (str, optional): The priority level of the task. Defaults to 'medium'.
            tags (list, optional): The list of tags for the task. Defaults to empty list.
            due_date (str, optional): The due date in 'YYYY-MM-DD' format. Defaults to None.
            recurrence (str, optional): The recurrence pattern. Defaults to 'none'.

        Returns:
            int: The ID of the newly created task
        """
        task = Task(self.next_id, title, description, priority=priority, tags=tags,
                   due_date=due_date, recurrence=recurrence)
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
            field (str): The field to update ('title', 'description', 'complete', 'priority', 'tags', 'due_date', or 'recurrence')
            value (any): The new value for the field

        Returns:
            bool: True if the update was successful, False otherwise
        """
        valid_fields = {'title', 'description', 'complete', 'priority', 'tags', 'due_date', 'recurrence'}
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
            elif field == 'complete':
                setattr(task, field, bool(value))
            elif field == 'priority':
                if value not in ['high', 'medium', 'low']:
                    return False
                setattr(task, field, value)
            elif field == 'tags':
                if not isinstance(value, list):
                    return False
                setattr(task, field, value)
            elif field == 'due_date':
                if value is not None:
                    Task.validate_date_format(value)
                setattr(task, field, value)
            elif field == 'recurrence':
                if value not in ['none', 'daily', 'weekly', 'monthly']:
                    return False
                setattr(task, field, value)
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
        If the task is recurring, create a new instance with the next due date.

        Args:
            task_id (int): The ID of the task to mark

        Returns:
            bool: True if the marking was successful, False otherwise
        """
        task = self.get_task(task_id)
        if task is None:
            return False

        # Check if the task is recurring and was incomplete before
        is_recurring = task.recurrence != 'none'
        was_incomplete = not task.complete

        # Toggle the completion status
        task.complete = not task.complete

        # If the task is recurring and was marked as complete, create a new instance
        if is_recurring and was_incomplete and task.complete:
            self.create_next_instance(task)

        return True

    def create_next_instance(self, task: Task) -> bool:
        """
        Create a new instance of a recurring task with the next due date.

        Args:
            task (Task): The recurring task to create a new instance for

        Returns:
            bool: True if the new instance was created successfully, False otherwise
        """
        next_due_date = task.get_next_due_date()
        if next_due_date is None:
            return False

        # Create a new task with the same properties but with the next due date
        new_task_id = self.next_id
        new_task = Task(
            task_id=new_task_id,
            title=task.title,
            description=task.description,
            complete=False,  # New instances are not complete
            priority=task.priority,
            tags=task.tags.copy(),  # Copy the tags
            due_date=next_due_date,
            recurrence=task.recurrence
        )

        self.tasks.append(new_task)
        self.next_id += 1
        return True

    def set_priority(self, task_id: int, priority: str) -> bool:
        """
        Set the priority of a task by ID.

        Args:
            task_id (int): The ID of the task to update
            priority (str): The priority level ('high', 'medium', 'low')

        Returns:
            bool: True if the update was successful, False otherwise
        """
        if priority not in ['high', 'medium', 'low']:
            return False

        task = self.get_task(task_id)
        if task is None:
            return False

        task.priority = priority
        return True

    def add_tags(self, task_id: int, tags: list) -> bool:
        """
        Add tags to a task by ID.

        Args:
            task_id (int): The ID of the task to update
            tags (list): The list of tags to add

        Returns:
            bool: True if the update was successful, False otherwise
        """
        task = self.get_task(task_id)
        if task is None:
            return False

        for tag in tags:
            if tag not in task.tags:
                task.tags.append(tag)

        return True

    def remove_tag(self, task_id: int, tag: str) -> bool:
        """
        Remove a tag from a task by ID.

        Args:
            task_id (int): The ID of the task to update
            tag (str): The tag to remove

        Returns:
            bool: True if the update was successful, False otherwise
        """
        task = self.get_task(task_id)
        if task is None:
            return False

        if tag in task.tags:
            task.tags.remove(tag)
            return True

        return False

    def set_due_date(self, task_id: int, due_date: str) -> bool:
        """
        Set the due date of a task by ID.

        Args:
            task_id (int): The ID of the task to update
            due_date (str): The due date in 'YYYY-MM-DD' format

        Returns:
            bool: True if the update was successful, False otherwise
        """
        if due_date is not None:
            try:
                Task.validate_date_format(due_date)
            except ValueError:
                return False

        task = self.get_task(task_id)
        if task is None:
            return False

        task.due_date = due_date
        return True

    def set_recurrence(self, task_id: int, recurrence: str) -> bool:
        """
        Set the recurrence pattern of a task by ID.

        Args:
            task_id (int): The ID of the task to update
            recurrence (str): The recurrence pattern ('none', 'daily', 'weekly', 'monthly')

        Returns:
            bool: True if the update was successful, False otherwise
        """
        if recurrence not in ['none', 'daily', 'weekly', 'monthly']:
            return False

        task = self.get_task(task_id)
        if task is None:
            return False

        task.recurrence = recurrence
        return True

    def get_overdue_tasks(self) -> list:
        """
        Get all overdue tasks.

        Returns:
            list: A list of tasks that are overdue
        """
        overdue_tasks = []
        for task in self.tasks:
            if task.is_overdue():
                overdue_tasks.append(task)
        return overdue_tasks

    def get_upcoming_tasks(self, days: int = 7) -> list:
        """
        Get tasks due in the next specified number of days.

        Args:
            days (int): Number of days to look ahead (default: 7)

        Returns:
            list: A list of tasks due in the next 'days' days
        """
        import datetime
        upcoming_tasks = []
        today = datetime.date.today()
        future_date = today + datetime.timedelta(days=days)

        for task in self.tasks:
            if task.due_date is not None and not task.complete:
                try:
                    due_date_obj = datetime.datetime.strptime(task.due_date, '%Y-%m-%d').date()
                    if today <= due_date_obj <= future_date:
                        upcoming_tasks.append(task)
                except ValueError:
                    # Skip tasks with invalid date format
                    continue
        return upcoming_tasks

    def get_tasks_due_today(self) -> list:
        """
        Get tasks due today.

        Returns:
            list: A list of tasks due today
        """
        import datetime
        today_tasks = []
        today = datetime.date.today()

        for task in self.tasks:
            if task.due_date is not None and not task.complete:
                try:
                    due_date_obj = datetime.datetime.strptime(task.due_date, '%Y-%m-%d').date()
                    if due_date_obj == today:
                        today_tasks.append(task)
                except ValueError:
                    # Skip tasks with invalid date format
                    continue
        return today_tasks

    def get_tasks_due_tomorrow(self) -> list:
        """
        Get tasks due tomorrow.

        Returns:
            list: A list of tasks due tomorrow
        """
        import datetime
        tomorrow_tasks = []
        tomorrow = datetime.date.today() + datetime.timedelta(days=1)

        for task in self.tasks:
            if task.due_date is not None and not task.complete:
                try:
                    due_date_obj = datetime.datetime.strptime(task.due_date, '%Y-%m-%d').date()
                    if due_date_obj == tomorrow:
                        tomorrow_tasks.append(task)
                except ValueError:
                    # Skip tasks with invalid date format
                    continue
        return tomorrow_tasks

    def search_tasks(self, keyword: str) -> list:
        """
        Search tasks by keyword in title, description, or tags.

        Args:
            keyword (str): The keyword to search for (case-insensitive)

        Returns:
            list: A list of tasks that match the search criteria
        """
        keyword_lower = keyword.lower()
        matching_tasks = []

        for task in self.tasks:
            # Check if keyword is in title, description, or tags
            if (keyword_lower in task.title.lower() or
                keyword_lower in task.description.lower() or
                any(keyword_lower in tag.lower() for tag in task.tags)):
                matching_tasks.append(task)

        return matching_tasks

    def filter_by_status(self, status: str) -> list:
        """
        Filter tasks by completion status.

        Args:
            status (str): The status to filter by ('complete', 'incomplete', 'all')

        Returns:
            list: A list of tasks that match the status filter
        """
        if status == 'complete':
            return [task for task in self.tasks if task.complete]
        elif status == 'incomplete':
            return [task for task in self.tasks if not task.complete]
        elif status == 'all':
            return self.tasks.copy()
        else:
            # Return empty list for invalid status
            return []

    def filter_by_priority(self, priority: str) -> list:
        """
        Filter tasks by priority level.

        Args:
            priority (str): The priority to filter by ('high', 'medium', 'low', 'all')

        Returns:
            list: A list of tasks that match the priority filter
        """
        if priority == 'all':
            return self.tasks.copy()
        elif priority in ['high', 'medium', 'low']:
            return [task for task in self.tasks if task.priority == priority]
        else:
            # Return empty list for invalid priority
            return []

    def filter_by_tag(self, tag: str) -> list:
        """
        Filter tasks by tag.

        Args:
            tag (str): The tag to filter by

        Returns:
            list: A list of tasks that have the specified tag
        """
        return [task for task in self.tasks if tag in task.tags]

    def filter_tasks(self, status: str = None, priority: str = None, tag: str = None) -> list:
        """
        Filter tasks by multiple criteria.

        Args:
            status (str, optional): The status to filter by ('complete', 'incomplete', 'all')
            priority (str, optional): The priority to filter by ('high', 'medium', 'low', 'all')
            tag (str, optional): The tag to filter by

        Returns:
            list: A list of tasks that match all specified filter criteria
        """
        filtered_tasks = self.tasks.copy()

        if status is not None:
            if status == 'complete':
                filtered_tasks = [task for task in filtered_tasks if task.complete]
            elif status == 'incomplete':
                filtered_tasks = [task for task in filtered_tasks if not task.complete]

        if priority is not None:
            if priority in ['high', 'medium', 'low']:
                filtered_tasks = [task for task in filtered_tasks if task.priority == priority]

        if tag is not None:
            filtered_tasks = [task for task in filtered_tasks if tag in task.tags]

        return filtered_tasks

    def sort_by_priority(self) -> list:
        """
        Sort tasks by priority (high -> medium -> low).

        Returns:
            list: A list of tasks sorted by priority
        """
        priority_order = {'high': 0, 'medium': 1, 'low': 2}
        return sorted(self.tasks, key=lambda task: priority_order[task.priority])

    def sort_alphabetically(self) -> list:
        """
        Sort tasks alphabetically by title.

        Returns:
            list: A list of tasks sorted alphabetically by title
        """
        return sorted(self.tasks, key=lambda task: task.title.lower())

    def sort_by_due_date(self) -> list:
        """
        Sort tasks by due date (soonest first), with None dates coming last.

        Returns:
            list: A list of tasks sorted by due date (None dates come last)
        """
        from datetime import datetime
        def get_sort_key(task):
            if task.due_date is None:
                # For tasks without due dates, sort by ID to maintain consistent ordering
                return (True, None, task.id)  # True means it comes after tasks with due dates
            else:
                try:
                    # Convert date string to date object for proper comparison
                    due_date_obj = datetime.strptime(task.due_date, '%Y-%m-%d').date()
                    return (False, due_date_obj, task.id)  # False means it comes before tasks without due dates
                except ValueError:
                    # If the date format is invalid, treat it as having no due date
                    return (True, None, task.id)

        return sorted(self.tasks, key=get_sort_key)

    def sort_by_priority_and_due_date(self) -> list:
        """
        Sort tasks by due date (soonest first), then by priority (high to low), then by ID.

        Returns:
            list: A list of tasks sorted by due date, then priority, then ID
        """
        from datetime import datetime
        priority_order = {'high': 0, 'medium': 1, 'low': 2}

        def get_sort_key(task):
            # Primary sort: by due date (soonest first), None dates come last
            if task.due_date is None:
                due_date_key = (True, None)  # True means it comes after tasks with due dates
            else:
                try:
                    due_date_obj = datetime.strptime(task.due_date, '%Y-%m-%d').date()
                    due_date_key = (False, due_date_obj)  # False means it comes before tasks without due dates
                except ValueError:
                    # If the date format is invalid, treat it as having no due date
                    due_date_key = (True, None)

            # Secondary sort: by priority (high to low)
            priority_key = priority_order[task.priority]

            # Tertiary sort: by ID for consistent ordering
            id_key = task.id

            return due_date_key[0], due_date_key[1], priority_key, id_key

        return sorted(self.tasks, key=get_sort_key)

    def sort_tasks(self, criteria: str) -> list:
        """
        Sort tasks by the specified criteria.

        Args:
            criteria (str): The criteria to sort by ('priority', 'alpha', 'due', 'default', 'intelligent')

        Returns:
            list: A list of tasks sorted according to the specified criteria
        """
        if criteria == 'priority':
            return self.sort_by_priority()
        elif criteria == 'alpha':
            return self.sort_alphabetically()
        elif criteria == 'due':
            return self.sort_by_due_date()
        elif criteria == 'intelligent':
            # Intelligent sort: by due date (soonest first), then by priority (high to low), then by ID
            return self.sort_by_priority_and_due_date()
        elif criteria == 'default':
            # Return tasks sorted by ID (original order)
            return sorted(self.tasks, key=lambda task: task.id)
        else:
            # For invalid criteria, return tasks sorted by ID
            return sorted(self.tasks, key=lambda task: task.id)