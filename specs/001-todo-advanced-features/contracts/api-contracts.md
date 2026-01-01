# API Contracts: Todo App Advanced Features

## Task Management with Dates & Recurrence

### Add Task with Due Date and Recurrence
- **Command**: `add "title" ["description"] [--due YYYY-MM-DD] [--recurrence daily|weekly|monthly]`
- **Input**: Title (required), description (optional), due date (optional), recurrence pattern (optional)
- **Output**: Task ID and confirmation message
- **Error cases**: Invalid date format, invalid recurrence pattern

### Update Task with Due Date and Recurrence
- **Command**: `update <task_id> <field> <value>` (field can be 'due_date' or 'recurrence')
- **Input**: Task ID, field name, new value
- **Output**: Success confirmation
- **Error cases**: Invalid date format, invalid recurrence pattern, invalid task ID

## Due Date Features

### View Tasks with Due Dates
- **Command**: `view`
- **Output**: List of all tasks with due dates displayed in "Due: YYYY-MM-DD" format
- **Sorting**: By due date (soonest first), then by priority, then by ID
- **Visual indicators**: Overdue tasks marked with "**OVERDUE**"

### Upcoming Reminders
- **Command**: `upcoming` or `reminders`
- **Input**: None
- **Output**: Tasks due today, tomorrow, and within next 7 days
- **Grouping**: By date for easy planning
- **Format**: [status] (priority) title - description Due: date #tags [recurrence]

## Recurring Task Management

### Mark Recurring Task Complete
- **Command**: `mark <task_id>`
- **Input**: Task ID of a recurring task
- **Output**: Confirmation message and information about new instance creation
- **Behavior**: Original task marked complete, new instance created with next due date
- **Error cases**: Invalid task ID

## Date Validation

### Date Format Validation
- **Requirement**: All dates must be in "YYYY-MM-DD" format
- **Validation**: Using datetime.strptime for proper date validation
- **Error handling**: Clear error messages for invalid dates