# Research: Command-line Todo Application

**Feature**: 1-todo-app
**Date**: 2025-12-30
**Status**: Completed

## Decision: Console Command Parsing
**Rationale**: Need to parse user commands in the format 'command [args]' where commands include 'add', 'delete', 'update', 'view', 'mark', 'exit'. The most straightforward approach is to use Python's built-in string methods to split the input and handle each command type with conditional logic.

**Alternatives considered**: 
- Using a dedicated command parsing library (rejected - violates "no external libraries" constraint)
- Regular expressions for parsing (overkill for simple commands)

## Decision: Task ID Management
**Rationale**: Use a class-level counter in the TodoList class to ensure auto-incrementing IDs. This ensures each task gets a unique ID without requiring complex tracking.

**Alternatives considered**:
- Using list indices as IDs (problematic when tasks are deleted)
- Using UUIDs (unnecessarily complex for this use case)

## Decision: Error Handling Strategy
**Rationale**: Implement try-except blocks around operations that could fail (like accessing tasks by ID) and provide user-friendly error messages. This meets the requirement to handle invalid inputs gracefully.

**Alternatives considered**:
- Pre-validating inputs before operations (possible but try-catch is more straightforward)

## Decision: Task Storage Structure
**Rationale**: Use a Python list to store Task objects, as specified in the constitution. This meets the in-memory storage requirement and allows for easy iteration when viewing tasks.

**Alternatives considered**:
- Using a dictionary with IDs as keys (would complicate sequential operations like viewing all tasks)