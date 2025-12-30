# Quickstart Guide: Command-line Todo Application

**Feature**: 1-todo-app
**Date**: 2025-12-30

## Running the Application

To run the todo application, execute the following command from the project root:

```bash
python -m src.main
```

or if you're in the src directory:

```bash
python main.py
```

## Available Commands

Once the application is running, you can use the following commands:

- `add "title" "description"` - Add a new task with the given title and description
- `view` - View all tasks with their completion status
- `mark <id>` - Toggle the completion status of a task by its ID
- `update <id> <field> <value>` - Update a field of a task (field can be 'title' or 'description')
- `delete <id>` - Delete a task by its ID
- `exit` - Exit the application

## Example Usage

```
> add "Buy groceries" "Milk, bread, eggs"
Task added with ID: 1

> add "Walk the dog" "After dinner"
Task added with ID: 2

> view
1. [ ] Buy groceries - Milk, bread, eggs
2. [x] Walk the dog - After dinner

> mark 1
Task 1 marked as complete

> view
1. [x] Buy groceries - Milk, bread, eggs
2. [ ] Walk the dog - After dinner

> exit
Goodbye!
```

## Error Handling

The application handles errors gracefully:

- Invalid commands will show an error message
- Invalid task IDs will show an error message
- Invalid field names in update commands will show an error message
- Empty input will prompt for valid input