"""
Main application loop for the todo application.

This module contains the main loop that handles user interaction,
command processing, and application flow.
"""

from todo_list import TodoList
from parser import parse_command, validate_task_id


class TodoApp:
    """
    Main application class for the todo application.
    """
    
    def __init__(self):
        """
        Initialize the todo application.
        """
        self.todo_list = TodoList()
        self.running = True
    
    def run(self):
        """
        Run the main application loop.
        """
        print("Welcome to the Todo Application!")
        print("Available commands: add, view, mark, update, delete, exit")
        print("Type 'help' for more information on commands.")
        
        while self.running:
            try:
                user_input = input("\n> ").strip()
                if not user_input:
                    print("Please enter a command. Type 'help' for available commands.")
                    continue
                
                command, args = parse_command(user_input)
                
                if command is None:
                    print("Invalid command. Type 'help' for available commands.")
                    continue
                
                self.execute_command(command, args)
            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break
            except EOFError:
                print("\n\nGoodbye!")
                break
    
    def execute_command(self, command: str, args: list):
        """
        Execute a command with the given arguments.

        Args:
            command (str): The command to execute
            args (list): The arguments for the command
        """
        try:
            if command == 'add':
                self.add_task(args)
            elif command == 'view':
                self.view_tasks()
            elif command == 'mark':
                self.mark_task(args)
            elif command == 'update':
                self.update_task(args)
            elif command == 'delete':
                self.delete_task(args)
            elif command == 'exit':
                self.exit_app()
            elif command == 'help':
                self.show_help()
            else:
                print(f"Unknown command: {command}. Type 'help' for available commands.")
        except Exception as e:
            print(f"An error occurred while processing the command: {e}")
    
    def add_task(self, args: list):
        """
        Add a new task.
        
        Args:
            args (list): Arguments for the add command [title, description]
        """
        if len(args) < 1:
            print("Usage: add \"title\" [\"description\"]")
            return
        
        title = args[0]
        description = args[1] if len(args) > 1 else ""
        
        task_id = self.todo_list.add_task(title, description)
        print(f"Task added with ID: {task_id}")
    
    def view_tasks(self, args: list = None):
        """
        View all tasks.
        
        Args:
            args (list, optional): Arguments for the view command (none expected)
        """
        tasks = self.todo_list.get_all_tasks()
        
        if not tasks:
            print("No tasks in the list.")
            return
        
        for task in tasks:
            status = "[x]" if task.complete else "[ ]"
            if task.description:
                print(f"{task.id}. {status} {task.title} - {task.description}")
            else:
                print(f"{task.id}. {status} {task.title}")
    
    def mark_task(self, args: list):
        """
        Mark a task as complete/incomplete.
        
        Args:
            args (list): Arguments for the mark command [task_id]
        """
        if len(args) != 1:
            print("Usage: mark <id>")
            return
        
        task_id = validate_task_id(args[0])
        if task_id is None:
            print("Invalid task ID. Please provide a positive integer.")
            return
        
        success = self.todo_list.mark_task(task_id)
        if success:
            task = self.todo_list.get_task(task_id)
            status = "complete" if task.complete else "incomplete"
            print(f"Task {task_id} marked as {status}.")
        else:
            print(f"Task with ID {task_id} not found.")
    
    def update_task(self, args: list):
        """
        Update a task's details.
        
        Args:
            args (list): Arguments for the update command [task_id, field, value]
        """
        if len(args) != 3:
            print("Usage: update <id> <field> <value>")
            return
        
        task_id = validate_task_id(args[0])
        if task_id is None:
            print("Invalid task ID. Please provide a positive integer.")
            return
        
        field = args[1]
        value = args[2]
        
        if field not in ['title', 'description', 'complete']:
            print("Invalid field. Valid fields are: title, description, complete")
            return
        
        # Special handling for 'complete' field which should be boolean
        if field == 'complete':
            if value.lower() in ['true', '1', 'yes', 'on']:
                value = True
            elif value.lower() in ['false', '0', 'no', 'off']:
                value = False
            else:
                print("Invalid value for 'complete' field. Use true/false, 1/0, yes/no, or on/off.")
                return
        
        success = self.todo_list.update_task(task_id, field, value)
        if success:
            print(f"Task {task_id} updated successfully.")
        else:
            print(f"Failed to update task with ID {task_id}.")
    
    def delete_task(self, args: list):
        """
        Delete a task.
        
        Args:
            args (list): Arguments for the delete command [task_id]
        """
        if len(args) != 1:
            print("Usage: delete <id>")
            return
        
        task_id = validate_task_id(args[0])
        if task_id is None:
            print("Invalid task ID. Please provide a positive integer.")
            return
        
        success = self.todo_list.delete_task(task_id)
        if success:
            print(f"Task {task_id} deleted successfully.")
        else:
            print(f"Task with ID {task_id} not found.")
    
    def exit_app(self, args: list = None):
        """
        Exit the application.
        
        Args:
            args (list, optional): Arguments for the exit command (none expected)
        """
        print("Goodbye!")
        self.running = False
    
    def show_help(self, args: list = None):
        """
        Show help information.
        
        Args:
            args (list, optional): Arguments for the help command (none expected)
        """
        print("\nAvailable commands:")
        print("  add \"title\" [\"description\"] - Add a new task")
        print("  view - View all tasks")
        print("  mark <id> - Toggle completion status of a task")
        print("  update <id> <field> <value> - Update a task field (title, description, complete)")
        print("  delete <id> - Delete a task")
        print("  exit - Exit the application")
        print("  help - Show this help message")


def main():
    """
    Main entry point for the application.
    """
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()