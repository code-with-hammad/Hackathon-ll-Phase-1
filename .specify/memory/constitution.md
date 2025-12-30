<!-- 
Sync Impact Report:
Version change: N/A (initial version) → 1.0.0
Modified principles: N/A
Added sections: All principles and sections added as initial content
Removed sections: N/A
Templates requiring updates: N/A (initial creation)
Follow-up TODOs: None
-->
# Todo App Constitution

## Core Principles

### Spec Adherence
All development strictly follows the provided specification. No additional features beyond what is explicitly described in the spec. If something is ambiguous, note it in comments but do not assume or extend functionality.

### Clean Code Standards
Follow PEP 8: 4-space indentation, 79-char line limit, snake_case for variables/functions. Use meaningful names (e.g., add_task instead of add). Implement modular structure using classes where appropriate (e.g., Task, TodoList). Keep functions short and single-responsibility.

### Error Handling
Use try-except for common errors (e.g., KeyError for invalid IDs). Provide user-friendly error messages to users. Handle edge cases gracefully without crashing the application.

### No Globals
Encapsulate all state in classes rather than using global variables. Maintain clean separation of concerns by keeping data and functionality within appropriate class boundaries.

### Console Interaction
Use input() for command processing. Implement a continuous loop with supported commands: 'add', 'delete <id>', 'update <id> <field> <value>', 'view', 'mark <id>', 'exit'. Maintain a responsive and intuitive command-line interface.

### Status Display Convention
Use '[ ]' for incomplete tasks and '[x]' for complete tasks in the view list. Maintain consistent visual representation of task completion status for user clarity.

## Additional Constraints

### In-Memory Storage
Store all tasks in a list of Task objects in memory only. No persistence to files or databases. Data will be lost when the application exits. This is intentional for Phase 1 requirements.

### Task Structure
Each Task must have: id (int, auto-increment), title (str), description (str), complete (bool, default False). Maintain these attributes consistently across all operations.

### Technology Constraints
Use Python 3.10+ built-ins only. No external libraries unless explicitly specified in requirements. Leverage standard library components exclusively to maintain simplicity and portability.

## Development Workflow

### Implementation Process
When given a spec, generate code as a single Python file or module snippet. Include docstrings for classes/functions. If updating existing code, provide diffs or full updated file. End with a test suggestion.

### Testing Approach
After implementation, suggest testing approach: e.g., "Run the app and test adding a task." Verify all specified functionality works as expected before considering implementation complete.

## Governance

All development must comply with these constitutional principles. Amendments require explicit documentation and approval process. All code reviews must verify compliance with these principles. When in doubt, prioritize simplicity and adherence to the specification over additional functionality.

**Version**: 1.0.0 | **Ratified**: 2025-01-01 | **Last Amended**: 2025-12-30