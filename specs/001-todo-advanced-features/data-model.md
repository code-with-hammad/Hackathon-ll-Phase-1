# Data Model: Todo App Advanced Features

## Task Entity

### Fields
- **id** (int): Auto-incrementing unique identifier for the task
- **title** (str): The title of the task (required, non-empty)
- **description** (str): Optional description of the task (default: empty string)
- **complete** (bool): Completion status of the task (default: False)
- **priority** (str): Priority level of the task ('high', 'medium', 'low', default: 'medium')
- **tags** (list[str]): List of tags associated with the task (default: empty list)
- **due_date** (str, optional): Due date in 'YYYY-MM-DD' format (default: None)
- **recurrence** (str): Recurrence pattern ('none', 'daily', 'weekly', 'monthly', default: 'none')

### Validation Rules
- title: Must be a non-empty string
- priority: Must be one of 'high', 'medium', 'low'
- tags: Must be a list of strings
- due_date: If provided, must be in 'YYYY-MM-DD' format and a valid date
- recurrence: Must be one of 'none', 'daily', 'weekly', 'monthly'

### State Transitions
- complete: Can transition from False to True (mark complete) or True to False (mark incomplete)
- priority: Can be updated to any valid priority value
- tags: Can be added to or removed from the list
- due_date: Can be set to a valid date string or None
- recurrence: Can be updated to any valid recurrence pattern

## TodoList Entity

### Fields
- **tasks** (list[Task]): List of Task objects
- **next_id** (int): The next ID to assign to a new task

### Relationships
- One TodoList contains many Tasks
- Each Task belongs to one TodoList

### Operations
- Add, view, update, delete, mark tasks (existing functionality)
- Set priority for tasks (from intermediate level)
- Add/remove tags for tasks (from intermediate level)
- Search tasks by keyword (from intermediate level)
- Filter tasks by criteria (from intermediate level)
- Sort tasks by various attributes (from intermediate level)
- Handle recurring tasks (new functionality)
- Detect and highlight overdue tasks (new functionality)
- List upcoming tasks (new functionality)