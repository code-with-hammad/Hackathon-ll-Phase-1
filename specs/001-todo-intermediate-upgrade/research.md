# Research Findings: Todo App Intermediate Upgrade

## Decision: Task Model Extension
**Rationale**: Need to extend the existing Task class to include priority and tags fields as specified.
**Alternatives considered**: 
- Separate metadata class (would complicate the design)
- JSON field for additional properties (would not be as clean)

## Decision: Priority Implementation
**Rationale**: Implement priority as a string field with values 'high', 'medium', 'low' with 'medium' as default, as specified in the requirements.
**Alternatives considered**:
- Integer values (0, 1, 2) (less readable)
- Enum class (would require additional imports, not necessary for this simple case)

## Decision: Tags Implementation
**Rationale**: Implement tags as a list of strings, allowing multiple tags per task as specified.
**Alternatives considered**:
- Comma-separated string (harder to manipulate)
- Set instead of list (wouldn't preserve order)

## Decision: Command Structure
**Rationale**: Add new commands following the existing pattern: 'priority <id> <level>', 'tag <id> <tag1> [tag2...]', 'search <keyword>', 'filter <criteria>', 'sort <criteria>'.
**Alternatives considered**:
- Different command syntax (would be inconsistent with existing commands)

## Decision: Search Implementation
**Rationale**: Implement case-insensitive substring search across title, description, and tags.
**Alternatives considered**:
- Regex search (overly complex for this requirement)
- Exact match only (not user-friendly)

## Decision: Filter Implementation
**Rationale**: Implement filters for status, priority, and tags with the ability to combine them.
**Alternatives considered**:
- Separate filter commands for each type (would be less flexible)

## Decision: Sort Implementation
**Rationale**: Implement sorting with temporary view changes that don't affect the underlying task order.
**Alternatives considered**:
- Permanent reordering (would be more complex and potentially confusing)

## Decision: Display Format
**Rationale**: Update the display format to show priority and tags clearly: [ ] Task title (high) #tag1 #tag2
**Alternatives considered**:
- Different visual indicators (this approach is clear and follows common conventions)