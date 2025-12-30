# Quickstart Guide: Todo App Intermediate Upgrade

## Getting Started

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd ToDo_APP
   ```

2. Run the application:
   ```bash
   python src/main.py
   ```

## New Features

### Priorities & Tags
- Add tasks with priority: `add "Task title" --priority high`
- Add tasks with tags: `add "Task title" --tag work personal`
- Set priority for existing task: `priority 1 high`
- Add tags to existing task: `tag 1 work urgent`
- Remove tags: `untag 1 work`

### Search & Filter
- Search tasks: `search keyword`
- Filter by status: `filter status complete`
- Filter by priority: `filter priority high`
- Filter by tag: `filter tag work`
- Combine filters: `filter priority high status incomplete`

### Sort Tasks
- Sort by priority: `sort priority`
- Sort alphabetically: `sort alpha`
- Sort by due date: `sort due`
- Reset to default: `sort default`

## Existing Commands
- Add task: `add "Title" "Description"`
- View tasks: `view`
- Mark task: `mark 1`
- Update task: `update 1 title "New title"`
- Delete task: `delete 1`
- Help: `help`
- Exit: `exit`

## Example Workflow

```
> add "Complete project proposal" "Finish the project proposal document" --priority high --tag work
Task added with ID: 1 (high) #work

> add "Buy groceries" "Milk, eggs, bread" --priority medium --tag personal
Task added with ID: 2 (medium) #personal

> view
[ ] 1. (high) Complete project proposal - Finish the project proposal document #work
[ ] 2. (medium) Buy groceries - Milk, eggs, bread #personal

> priority 2 high
Task 2 priority updated to high.

> sort priority
Tasks sorted by priority.

> view
[ ] 1. (high) Complete project proposal - Finish the project proposal document #work
[ ] 2. (high) Buy groceries - Milk, eggs, bread #personal

> filter tag work
Showing 1 tasks matching filter: tag=work

> search proposal
Showing 1 tasks matching search: proposal
[ ] 1. (high) Complete project proposal - Finish the project proposal document #work
```