"""
Command parsing functionality for the todo application.

This module contains functions for parsing user commands in the format
'command [args]' where commands include 'add', 'delete', 'update', 'view', 'mark', 'exit'.
"""

import re


def parse_command(user_input: str) -> tuple:
    """
    Parse user input into command and arguments.
    
    Args:
        user_input (str): The raw user input
        
    Returns:
        tuple: A tuple containing (command, args) where command is the command
               string and args is a list of arguments
    """
    if not user_input or not user_input.strip():
        return None, []
    
    parts = user_input.strip().split()
    if not parts:
        return None, []
    
    command = parts[0].lower()
    args = parts[1:] if len(parts) > 1 else []
    
    # Special handling for commands that might have quoted arguments
    if command == 'add' and len(parts) > 1:
        # For add command, we want to handle quoted strings properly
        args = parse_quoted_args(user_input[len(command):].strip())
    elif command in ['update'] and len(parts) > 3:
        # For update command, we want to handle quoted strings for the value
        args = parse_update_args(user_input[len(command):].strip())
    
    return command, args


def parse_quoted_args(text: str) -> list:
    """
    Parse arguments that may contain quoted strings.
    
    Args:
        text (str): The text containing arguments
        
    Returns:
        list: A list of parsed arguments
    """
    # This regex finds quoted strings or non-whitespace sequences
    pattern = r'"([^"]*)"|\'([^\']*)\'|(\S+)'
    matches = re.findall(pattern, text)
    # Each match is a tuple of 3 groups, we want the one that's not empty
    args = [match[0] or match[1] or match[2] for match in matches]
    return args


def parse_update_args(text: str) -> list:
    """
    Parse arguments for the update command, handling quoted values.
    
    Args:
        text (str): The text containing update command arguments
        
    Returns:
        list: A list of parsed arguments [id, field, value]
    """
    parts = text.strip().split(None, 2)  # Split into at most 3 parts
    if len(parts) < 3:
        return parts
    
    # Handle the value part which might be quoted
    task_id = parts[0]
    field = parts[1]
    value = parse_quoted_args(parts[2])
    
    # If value was quoted, it will be a list with one element
    if len(value) == 1:
        value = value[0]
    else:
        # If it wasn't quoted, join the parts back
        value = parts[2]
    
    return [task_id, field, value]


def validate_task_id(task_id_str: str) -> int:
    """
    Validate and convert a task ID string to an integer.
    
    Args:
        task_id_str (str): The task ID as a string
        
    Returns:
        int: The task ID as an integer, or None if invalid
    """
    try:
        task_id = int(task_id_str)
        if task_id <= 0:
            return None
        return task_id
    except ValueError:
        return None