# API Contracts: Todo App Intermediate Upgrade

## Task Management

### Add Task with Priority and Tags
- **Command**: `add "title" ["description"] [--priority level] [--tag tag1 tag2...]`
- **Input**: Title (required), description (optional), priority (optional, default: medium), tags (optional)
- **Output**: Task ID and confirmation message
- **Error cases**: Invalid priority value, empty title

### Update Task Priority
- **Command**: `priority <task_id> <priority_level>`
- **Input**: Task ID, priority level (high, medium, low)
- **Output**: Success or error message
- **Error cases**: Invalid task ID, invalid priority level

### Add Tags to Task
- **Command**: `tag <task_id> <tag1> [tag2 tag3...]`
- **Input**: Task ID, one or more tags
- **Output**: Success or error message
- **Error cases**: Invalid task ID

### Remove Tag from Task
- **Command**: `untag <task_id> <tag>`
- **Input**: Task ID, tag to remove
- **Output**: Success or error message
- **Error cases**: Invalid task ID, tag not found on task

## Search & Filter

### Search Tasks
- **Command**: `search <keyword>`
- **Input**: Search keyword
- **Output**: List of matching tasks
- **Error cases**: None (returns empty list if no matches)

### Filter Tasks
- **Command**: `filter <criteria> <value>`
- **Input**: Filter criteria (status, priority, tag) and value
- **Output**: List of matching tasks
- **Error cases**: Invalid criteria or value

## Sort Tasks

### Sort Tasks
- **Command**: `sort <criteria>`
- **Input**: Sort criteria (priority, alpha, due, default)
- **Output**: Success confirmation
- **Error cases**: Invalid sort criteria

## View Tasks

### View All Tasks
- **Command**: `view`
- **Output**: List of all tasks with priority and tags displayed
- **Format**: `[ ]/<x>` Task title (priority) - description #tag1 #tag2