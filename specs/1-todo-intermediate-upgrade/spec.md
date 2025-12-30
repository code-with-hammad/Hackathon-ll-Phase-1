# Feature Specification: Todo App Intermediate Upgrade

**Feature Branch**: `001-todo-intermediate-upgrade`
**Created**: 2025-01-01
**Status**: Draft
**Input**: User description: "Intermediate Level Upgrade for Command-line Todo Application Target audience: Hackathon judges looking for polished, practical todo apps; Python developers who want a usable daily tool beyond basic MVP; people evaluating spec-driven development skills with Spec-Kit Plus + Qwen. Focus: Take the already completed Basic Level (Add, Delete, Update, View, Mark Complete) and upgrade it to Intermediate Level by adding organization and usability features that make the app feel professional and actually useful in real life. Success criteria: - All 3 new features fully working and integrated smoothly with existing basic features. - Users can assign priority (high/medium/low) and tags/categories to tasks. - Users can search tasks by keyword (title or description) and filter by status, priority, or tag. - Users can sort the task list by priority, due date (if added), or alphabetically by title. - Console interface remains clean and intuitive — new commands are easy to discover and use. - No crashes or confusing behavior when using new features. - All new code generated via Spec-Kit Plus + Qwen, with specs saved in specs_history folder. - README updated to show new commands and examples. Constraints: - Technology: Still Python 3.10+ only, no external libraries (use built-ins only). - Storage: Keep in-memory only (no file/database yet). - Add minimal new fields to Task class: priority (str: 'high', 'medium', 'low'), tags (list of str), due_date (optional str in 'YYYY-MM-DD' format or None). - Commands should be simple and consistent (e.g., 'priority <id> high', 'tag <id> work personal', 'search work', 'filter priority high', 'sort priority'). - Timeline: Complete within next few hours (hackathon friendly). - Keep existing basic features unchanged and fully functional. Not building: - File or database persistence (save for next phase). - GUI, web, or mobile interface. - Recurring tasks, reminders, or notifications. - User accounts or multi-user support. - Overly complex search (e.g., regex, fuzzy matching) — simple keyword contains is enough. - Calendar integration or advanced date handling. Detailed Intermediate Features to Implement: 1. Priorities & Tags/Categories - Add priority field: high, medium, low (default: medium) - Add tags field: list of user-defined strings (e.g., work, home, urgent, shopping) - New commands: - priority <task_id> <level> → set priority - tag <task_id> <tag1> [tag2 tag3...] → add tags - untag <task_id> <tag> → remove one tag - Show priority and tags in the view list (e.g., [ ] Task title (high) #work #urgent) 2. Search & Filter - search <keyword> → show tasks where title or description contains keyword (case-insensitive) - filter status <complete/incomplete> → show only completed or incomplete - filter priority <high/medium/low> → show only matching priority - filter tag <tagname> → show only tasks with that tag - Combine filters if possible (e.g., filter priority high status incomplete) - Clear filter option to show all again 3. Sort Tasks - sort priority → high → medium → low order - sort alpha → alphabetical by title - sort due → upcoming due dates first (if due_date is set) - Default view: sorted by ID (original order) - Sorting should be temporary (affects display only) or persistent (your choice, but keep it simple) Deliverables: - Updated Task class with new fields - New methods in TodoList class for priority, tags, search, filter, sort - Updated view command to show new fields nicely - New commands added to main loop with clear help text - At least 3 new specs in specs_history (e.g., spec_v6_priorities_tags.md, spec_v7_search_filter.md, spec_v8_sort.md) - Final working app ready to impress judges with professional feel"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Assign Priorities and Tags to Tasks (Priority: P1)

As a user, I want to assign priority levels (high, medium, low) and tags to my tasks so that I can better organize and prioritize my work.

**Why this priority**: This is the foundational feature that enables better task organization, which is the core value proposition of the intermediate upgrade.

**Independent Test**: Users can add tasks with priorities and tags, and these attributes are displayed when viewing tasks. This delivers immediate value by making tasks more organized and actionable.

**Acceptance Scenarios**:

1. **Given** I have added a task, **When** I set its priority to high, **Then** the task displays with high priority indicator
2. **Given** I have added a task, **When** I add tags to it, **Then** the task displays with the assigned tags
3. **Given** I have a task with tags, **When** I remove a tag, **Then** the task no longer displays that tag

---

### User Story 2 - Search and Filter Tasks (Priority: P1)

As a user, I want to search for tasks by keyword and filter them by status, priority, or tag so that I can quickly find the tasks I need.

**Why this priority**: This provides immediate value by making it easier to navigate and find specific tasks among potentially many tasks.

**Independent Test**: Users can search for tasks containing specific keywords and filter tasks by various criteria. This delivers value by improving task discovery and navigation.

**Acceptance Scenarios**:

1. **Given** I have multiple tasks, **When** I search for a keyword that appears in some tasks, **Then** only matching tasks are displayed
2. **Given** I have tasks with different priorities, **When** I filter by high priority, **Then** only high priority tasks are displayed
3. **Given** I have tasks with different tags, **When** I filter by a specific tag, **Then** only tasks with that tag are displayed

---

### User Story 3 - Sort Tasks (Priority: P2)

As a user, I want to sort my tasks by priority, due date, or alphabetically so that I can organize them in a way that makes sense for my workflow.

**Why this priority**: This enhances the user experience by allowing for better organization and prioritization of tasks.

**Independent Test**: Users can sort tasks by different criteria and see the updated order. This delivers value by making task management more efficient.

**Acceptance Scenarios**:

1. **Given** I have multiple tasks with different priorities, **When** I sort by priority, **Then** tasks are ordered high → medium → low
2. **Given** I have multiple tasks, **When** I sort alphabetically, **Then** tasks are ordered by title
3. **Given** I have tasks with due dates, **When** I sort by due date, **Then** tasks are ordered by upcoming due dates first

---

### User Story 4 - View Enhanced Task Information (Priority: P2)

As a user, I want to see priority levels and tags when viewing my tasks so that I can quickly assess their importance and category.

**Why this priority**: This provides visual feedback for the new organizational features, making them useful in practice.

**Independent Test**: When viewing tasks, users can see priority levels and tags displayed clearly next to each task. This delivers value by making task organization visible and actionable.

**Acceptance Scenarios**:

1. **Given** I have tasks with priorities and tags, **When** I view the task list, **Then** priorities and tags are displayed clearly for each task
2. **Given** I have tasks with various attributes, **When** I use the view command, **Then** the display is clean and intuitive

### Edge Cases

- What happens when a user tries to set an invalid priority level (not high/medium/low)?
- How does the system handle empty or invalid tag names?
- What happens when a user tries to search for a non-existent keyword?
- How does the system handle sorting when no tasks exist?
- What happens when a user tries to filter by a tag that no tasks have?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST allow users to set priority (high, medium, low) for tasks with medium as default
- **FR-002**: System MUST allow users to add tags to tasks as user-defined strings
- **FR-003**: System MUST allow users to remove specific tags from tasks
- **FR-004**: System MUST allow users to search tasks by keyword in title or description (case-insensitive)
- **FR-005**: System MUST allow users to filter tasks by status (complete/incomplete)
- **FR-006**: System MUST allow users to filter tasks by priority level (high/medium/low)
- **FR-007**: System MUST allow users to filter tasks by tag
- **FR-008**: System MUST allow users to sort tasks by priority (high → medium → low)
- **FR-009**: System MUST allow users to sort tasks alphabetically by title
- **FR-010**: System MUST allow users to sort tasks by due date (if implemented)
- **FR-011**: System MUST display priority and tags when viewing tasks
- **FR-012**: System MUST maintain all existing basic functionality (add, delete, update, view, mark complete)
- **FR-013**: System MUST provide clear help text for all new commands
- **FR-014**: System MUST validate priority values to be only high, medium, or low
- **FR-015**: System MUST handle invalid inputs gracefully without crashing

### Key Entities

- **Task**: Represents a single todo item with id, title, description, completion status, priority (str: 'high', 'medium', 'low'), tags (list of str), and due_date (optional str in 'YYYY-MM-DD' format or None)
- **TodoList**: Represents a collection of tasks with methods for managing them including new functionality for priorities, tags, search, filter, and sort

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: All 3 new features (priorities/tags, search/filter, sort) are fully working and integrated smoothly with existing basic features
- **SC-002**: Users can assign priority (high/medium/low) and tags to tasks without errors
- **SC-003**: Users can search tasks by keyword and filter by status, priority, or tag with results displayed within 1 second
- **SC-004**: Users can sort the task list by priority, due date, or alphabetically by title with results displayed within 1 second
- **SC-005**: Console interface remains clean and intuitive with all new commands being easy to discover and use
- **SC-006**: No crashes or confusing behavior when using new features (error rate < 1%)
- **SC-007**: All new code is generated via Spec-Kit Plus + Qwen and specifications are saved in specs_history folder
- **SC-008**: README is updated to show new commands and examples
- **SC-009**: All existing basic features remain unchanged and fully functional after the upgrade