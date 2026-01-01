# Research Findings: Todo App Advanced Features

## Decision: Task Model Extension for Dates and Recurrence
**Rationale**: Need to extend the existing Task class to include due_date and recurrence fields as specified.
**Alternatives considered**: 
- Separate metadata class (would complicate the design)
- JSON field for additional properties (would not be as clean)

## Decision: Date Format
**Rationale**: Implement due_date as a string field in "YYYY-MM-DD" format as specified in the requirements.
**Alternatives considered**:
- datetime object (would require more complex serialization if persistence was added later)
- Unix timestamp (less human-readable)

## Decision: Recurrence Implementation
**Rationale**: Implement recurrence as a string field with values 'none', 'daily', 'weekly', 'monthly' with 'none' as default, as specified in the requirements.
**Alternatives considered**:
- Integer values (0, 1, 2, 3) (less readable)
- Enum class (would require additional imports, not necessary for this simple case)

## Decision: Date Calculation
**Rationale**: Use Python's built-in datetime module for date parsing and calculations to handle month boundaries, leap years, and year transitions correctly.
**Alternatives considered**:
- Manual date arithmetic (error-prone and complex)
- Third-party libraries (not allowed per constraints)

## Decision: Overdue Detection
**Rationale**: Compare task.due_date with current date using datetime.date.today() to identify overdue tasks.
**Alternatives considered**:
- External cron-like services (not applicable for console app)

## Decision: Visual Indicators for Overdue Tasks
**Rationale**: Use text-based indicators like "**OVERDUE**" rather than ANSI color codes for maximum compatibility across different terminals.
**Alternatives considered**:
- ANSI color codes (might not work in all terminal environments)

## Decision: Recurring Task Logic
**Rationale**: When marking a recurring task as complete, create a new task with the same properties but a future due date calculated based on the recurrence rule.
**Alternatives considered**:
- Modifying the existing task (would lose history of completion)
- Flagging as recurring complete (would complicate the data model)

## Decision: Default Sorting
**Rationale**: Sort tasks by due date (soonest first), then by priority, then by ID to provide intelligent task organization.
**Alternatives considered**:
- Only by priority (would ignore time sensitivity)
- Only by due date (would ignore priority levels)