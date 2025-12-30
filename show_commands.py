"""
Script to demonstrate the todo application commands.
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from main import TodoApp


def show_commands():
    """
    Show the available commands in the todo application.
    """
    app = TodoApp()
    print("Available commands in the todo application:")
    print("\nAvailable commands:")
    print("  add \"title\" [\"description\"] - Add a new task")
    print("  view - View all tasks")
    print("  mark <id> - Toggle completion status of a task")
    print("  update <id> <field> <value> - Update a task field (title, description, complete)")
    print("  delete <id> - Delete a task")
    print("  exit - Exit the application")
    print("  help - Show this help message")


if __name__ == "__main__":
    show_commands()