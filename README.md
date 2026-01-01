# Evolution of Todo - Phase 3: Advanced Features

A command-line todo application built with Python, following spec-driven development principles using Spec-Kit Plus and Qwen.

## Overview

This is an advanced-level, in-memory todo application that allows users to manage their tasks through a console interface. The application supports core task management features plus organization and usability enhancements: Add, View, Update, Delete, Mark Complete, Priorities, Tags, Search, Filter, Sort, Due Dates, Recurring Tasks, and Intelligent Reminders.

## Features

- Add new tasks with titles and optional descriptions
- View all tasks with clear completion status indicators
- Mark tasks as complete/incomplete
- Update task details (title, description)
- Delete tasks
- Assign priorities (high, medium, low) to tasks
- Add tags to tasks for better organization
- Search tasks by keyword in title, description, or tags
- Filter tasks by status, priority, or tag
- Sort tasks by priority, title, or due date
- Set due dates for tasks with overdue detection
- Create recurring tasks (daily, weekly, monthly) that auto-reschedule
- View upcoming tasks due today, tomorrow, or next 7 days
- Intelligent sorting by due date and priority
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

- `add "title" "description" --due YYYY-MM-DD --recurrence daily/weekly/monthly` - Add a new task with the given title and description
- `view` - View all tasks with their completion status
- `mark <id>` - Toggle the completion status of a task by its ID
- `update <id> <field> <value>` - Update a field of a task (field can be 'title', 'description', 'priority', 'due_date', 'recurrence')
- `delete <id>` - Delete a task by its ID
- `priority <id> <level>` - Set priority of a task (level: high, medium, low)
- `tag <id> <tag1> [tag2...]` - Add tags to a task
- `untag <id> <tag>` - Remove a tag from a task
- `search <keyword>` - Search tasks by keyword in title, description, or tags
- `filter <criteria> <value>` - Filter tasks (criteria: status, priority, tag)
- `sort <criteria>` - Sort tasks (criteria: priority, alpha, due, default)
- `upcoming` - Show tasks due today, tomorrow, or in the next 7 days
- `exit` - Exit the application
- `help` - Show help information

## Example Usage

```
> add "Buy groceries" "Milk, bread, eggs" --due 2025-01-10
Task added with ID: 1 (medium) Due: 2025-01-10

> add "Walk the dog" "After dinner" --due 2025-01-05 --recurrence daily
Task added with ID: 2 (medium) Due: 2025-01-05 [daily]

> view
2. [ ] (medium) Walk the dog - After dinner Due: 2025-01-05 #daily
1. [ ] (medium) Buy groceries - Milk, bread, eggs Due: 2025-01-10

> priority 1 high
Task 1 priority set to high.

> tag 1 shopping urgent
Tags added to task 1.

> view
2. [ ] (medium) Walk the dog - After dinner Due: 2025-01-05 [daily]
1. [ ] (high) Buy groceries - Milk, bread, eggs Due: 2025-01-10 #shopping #urgent

> mark 2
Task 2 marked as complete. New instance scheduled for 2025-01-06.

> view
3. [ ] (medium) Walk the dog - After dinner Due: 2025-01-06 [daily] (NEW INSTANCE)
1. [ ] (high) Buy groceries - Milk, bread, eggs Due: 2025-01-10 #shopping #urgent

> search groceries
Found 1 task(s) matching 'groceries':
1. [ ] (high) Buy groceries - Milk, bread, eggs Due: 2025-01-10 #shopping #urgent

> filter priority high
Showing 1 task(s) matching filter: priority=high
1. [ ] (high) Buy groceries - Milk, bread, eggs Due: 2025-01-10 #shopping #urgent

> sort alpha
Tasks sorted by alpha.
3. [ ] (medium) Walk the dog - After dinner Due: 2025-01-06 [daily] (NEW INSTANCE)
1. [ ] (high) Buy groceries - Milk, bread, eggs Due: 2025-01-10 #shopping #urgent

> upcoming
Tasks due today:
Tasks due tomorrow:
3. [ ] (medium) Walk the dog - After dinner Due: 2025-01-06 [daily] (NEW INSTANCE)
Tasks due in next 7 days:
1. [ ] (high) Buy groceries - Milk, bread, eggs Due: 2025-01-10 #shopping #urgent

> clear
Filters cleared. Now showing all tasks.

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