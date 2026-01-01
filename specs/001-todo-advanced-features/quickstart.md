# Quickstart Guide: Todo App Advanced Features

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

## New Advanced Features

### Due Dates
- Add tasks with due dates: `add "Task title" "Description" --due 2025-01-15`
- View tasks with due dates highlighted
- Tasks are sorted by due date (soonest first), then by priority

### Recurring Tasks
- Add recurring tasks: `add "Daily habit" --due 2025-01-05 --recurrence daily`
- Supported patterns: daily, weekly, monthly
- When marked complete, new instance is automatically created with next due date

### Overdue Detection
- Overdue tasks are visually highlighted in the task list
- Clear indicators for tasks past their due date

### Upcoming Reminders
- View upcoming tasks: `upcoming` or `reminders`
- Shows tasks due today, tomorrow, or within the next 7 days
- Grouped by date for easy planning

## Existing Commands (from previous phases)
- Add task: `add "Title" "Description"`
- View tasks: `view`
- Mark task: `mark 1`
- Update task: `update 1 title "New title"`
- Delete task: `delete 1`
- Priority: `priority 1 high`
- Tag: `tag 1 work urgent`
- Search: `search keyword`
- Filter: `filter status complete`
- Sort: `sort priority`
- Help: `help`
- Exit: `exit`

## Example Workflow

```
> add "Morning workout" --due 2025-01-05 --recurrence daily
Task added with ID: 1 (medium) Due: 2025-01-05 [daily]

> add "Team meeting" "Weekly sync" --due 2025-01-08 --recurrence weekly
Task added with ID: 2 (medium) Due: 2025-01-08 [weekly] #work

> view
1. [ ] (medium) Morning workout - Due: 2025-01-05 [daily]
2. [ ] (medium) Team meeting - Weekly sync Due: 2025-01-08 #work [weekly]

> mark 1
Task 1 marked as complete. New instance scheduled for 2025-01-06.

> upcoming
Tasks due today:
Tasks due tomorrow:
1. [ ] (medium) Morning workout - Due: 2025-01-06 [daily] (NEW INSTANCE)
Tasks due in next 7 days:
2. [ ] (medium) Team meeting - Weekly sync Due: 2025-01-08 #work [weekly]

> exit
Goodbye!
```