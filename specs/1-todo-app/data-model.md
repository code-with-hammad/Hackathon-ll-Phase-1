# Data Model: Command-line Todo Application

**Feature**: 1-todo-app
**Date**: 2025-12-30
**Status**: Completed

## Entities

### Task
Represents a single todo item with the following attributes:

- **id** (int): Auto-incrementing unique identifier for the task
- **title** (str): The title of the task (required)
- **description** (str): Optional description of the task (default: empty string)
- **complete** (bool): Completion status of the task (default: False)

### TodoList
Represents the collection of tasks with the following attributes and methods:

- **tasks** (list): A list of Task objects
- **next_id** (int): The next ID to assign to a new task

#### Methods:
- **add_task(title: str, description: str = "") -> int**: Creates a new task with the given title and description, assigns it the next available ID, adds it to the list, and returns the ID
- **get_task(task_id: int) -> Task**: Retrieves a task by its ID
- **get_all_tasks() -> list**: Returns all tasks in the list
- **update_task(task_id: int, field: str, value: any) -> bool**: Updates a specific field of a task by ID, returns True if successful
- **delete_task(task_id: int) -> bool**: Removes a task by ID from the list, returns True if successful
- **mark_task(task_id: int) -> bool**: Toggles the completion status of a task by ID, returns True if successful

## Relationships
- TodoList contains multiple Task objects
- Each Task belongs to one TodoList

## Validation Rules
- Task title must be a non-empty string
- Task ID must be a positive integer
- Task field updates must target valid fields (title, description, complete)
- Operations targeting non-existent task IDs must fail gracefully