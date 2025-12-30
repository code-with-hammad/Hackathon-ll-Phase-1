# Evolution of Todo - Phase 1

A command-line todo application built with Python, following spec-driven development principles using Spec-Kit Plus and Qwen.

## Overview

This is a simple, in-memory todo application that allows users to manage their tasks through a console interface. The application supports the core task management features: Add, View, Update, Delete, and Mark Complete.

## Features

- Add new tasks with titles and optional descriptions
- View all tasks with clear completion status indicators
- Mark tasks as complete/incomplete
- Update task details (title, description)
- Delete tasks
- Clean exit functionality

## Requirements

- Python 3.10 or higher
- No external libraries required (uses only built-in Python modules)

## How to Run

1. Clone the repository
2. Navigate to the project directory
3. Run the application:

```bash
python -m src.main
```

Or if you're in the src directory:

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
- `help` - Show help information

## Example Usage

```
> add "Buy groceries" "Milk, bread, eggs"
Task added with ID: 1

> add "Walk the dog" "After dinner"
Task added with ID: 2

> view
1. [ ] Buy groceries - Milk, bread, eggs
2. [ ] Walk the dog - After dinner

> mark 1
Task 1 marked as complete.

> view
1. [x] Buy groceries - Milk, bread, eggs
2. [ ] Walk the dog - After dinner

> exit
Goodbye!
```

## Project Structure

```
src/
├── __init__.py
├── models/
│   ├── __init__.py
│   └── task.py          # Task class definition
├── todo_list.py         # TodoList class with task management methods
├── parser.py            # Command parsing functionality
└── main.py              # Main application with console loop

tests/
├── test_task.py         # Unit tests for Task class
└── test_todo_list.py    # Integration tests for TodoList class

specs/
└── 1-todo-app/          # Specification files
    ├── spec.md
    ├── plan.md
    ├── data-model.md
    ├── research.md
    ├── quickstart.md
    └── tasks.md
```

## Development

This project was developed using a spec-driven approach with the following phases:
1. Specification of requirements
2. Technical planning
3. Task breakdown
4. Implementation following the defined tasks

## Testing

Unit and integration tests are included in the `tests/` directory. To run the tests:

```bash
python -m unittest discover tests
```

## License

This project is open source and available under the MIT License.