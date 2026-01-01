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
        self.current_view = None  # Store the current filtered view
    
    def run(self):
        """
        Run the main application loop.
        """
        print("Welcome to the Todo Application!")
        print("Available commands: add, view, mark, update, delete, priority, tag, untag, search, filter, sort, exit")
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
            elif command == 'priority':
                self.set_priority(args)
            elif command == 'tag':
                self.add_tags(args)
            elif command == 'untag':
                self.remove_tag(args)
            elif command == 'search':
                self.search_tasks(args)
            elif command == 'filter':
                self.filter_tasks(args)
            elif command == 'sort':
                self.sort_tasks_command(args)
            elif command == 'clear':
                self.clear_filter()
            elif command == 'reset':
                self.reset_sort()
            elif command == 'upcoming':
                self.upcoming_tasks(args)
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
            args (list): Arguments for the add command [title, description, --due, --recurrence]
        """
        if len(args) < 1:
            print("Usage: add \"title\" [\"description\"] [--due YYYY-MM-DD] [--recurrence daily|weekly|monthly]")
            return

        title = args[0]
        description = ""
        due_date = None
        recurrence = "none"

        # Process arguments
        i = 1
        while i < len(args):
            arg = args[i]
            if arg == '--due' and i + 1 < len(args):
                due_date = args[i + 1]
                try:
                    from models.task import Task
                    Task.validate_date_format(due_date)
                    i += 2  # Skip the due date value
                except ValueError as e:
                    print(f"Error: {e}")
                    return
            elif arg == '--recurrence' and i + 1 < len(args):
                recurrence_val = args[i + 1]
                if recurrence_val in ['daily', 'weekly', 'monthly']:
                    recurrence = recurrence_val
                    i += 2  # Skip the recurrence value
                else:
                    print(f"Error: Invalid recurrence value '{recurrence_val}'. Use 'daily', 'weekly', or 'monthly'.")
                    return
            else:
                # If it's not a flag, treat it as description
                if description:
                    description += " " + arg
                else:
                    description = arg
                i += 1

        task_id = self.todo_list.add_task(title, description, due_date=due_date, recurrence=recurrence)

        # Create a display string for the new task
        display_info = f"Task added with ID: {task_id}"
        if due_date:
            display_info += f" (medium) Due: {due_date}"
        if recurrence != 'none':
            display_info += f" [{recurrence}]"

        print(display_info)
    
    def view_tasks(self, args: list = None):
        """
        View all tasks.

        Args:
            args (list, optional): Arguments for the view command (none expected)
        """
        # Use current view if set, otherwise get all tasks with intelligent sorting
        if self.current_view is not None:
            # If there's a current view (from search, filter, etc.), use it as-is
            tasks = self.current_view
        else:
            # Apply intelligent sorting by default (by due date, then priority)
            tasks = self.todo_list.sort_by_priority_and_due_date()

        if not tasks:
            print("No tasks in the list.")
            return

        for task in tasks:
            status = "[x]" if task.complete else "[ ]"
            tags_str = " ".join([f"#{tag}" for tag in task.tags]) if task.tags else ""

            # Format due date if present
            due_date_str = f" Due: {task.due_date}" if task.due_date else ""

            # Format recurrence if not 'none'
            recurrence_str = f" [{task.recurrence}]" if task.recurrence != 'none' else ""

            # Check if task is overdue
            overdue_indicator = ""
            if task.is_overdue():
                overdue_indicator = " **OVERDUE**"

            if task.description:
                if tags_str:
                    print(f"{task.id}. {status} ({task.priority}) {task.title} - {task.description}{due_date_str} {tags_str}{recurrence_str}{overdue_indicator}")
                else:
                    print(f"{task.id}. {status} ({task.priority}) {task.title} - {task.description}{due_date_str}{recurrence_str}{overdue_indicator}")
            else:
                if tags_str:
                    print(f"{task.id}. {status} ({task.priority}) {task.title}{due_date_str} {tags_str}{recurrence_str}{overdue_indicator}")
                else:
                    print(f"{task.id}. {status} ({task.priority}) {task.title}{due_date_str}{recurrence_str}{overdue_indicator}")
    
    def mark_task(self, args: list):
        """
        Mark a task as complete/incomplete.
        If the task is recurring and marked complete, creates a new instance with the next due date.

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

        # Get the task before marking to check if it's recurring
        original_task = self.todo_list.get_task(task_id)
        if original_task is None:
            print(f"Task with ID {task_id} not found.")
            return

        is_recurring = original_task.recurrence != 'none'

        success = self.todo_list.mark_task(task_id)
        if success:
            task = self.todo_list.get_task(task_id)
            status = "complete" if task.complete else "incomplete"

            if task.complete and is_recurring:
                print(f"Task {task_id} marked as {status}. New instance scheduled for {original_task.get_next_due_date()}.")
            else:
                print(f"Task {task_id} marked as {status}.")
        else:
            print(f"Task with ID {task_id} not found.")
    
    def update_task(self, args: list):
        """
        Update a task's details.

        Args:
            args (list): Arguments for the update command [task_id, field, value]
        """
        if len(args) < 3:
            print("Usage: update <id> <field> <value>")
            print("  Fields: title, description, complete, priority, tags, due_date, recurrence")
            return

        task_id = validate_task_id(args[0])
        if task_id is None:
            print("Invalid task ID. Please provide a positive integer.")
            return

        field = args[1]
        value = args[2]

        if field not in ['title', 'description', 'complete', 'priority', 'tags', 'due_date', 'recurrence']:
            print("Invalid field. Valid fields are: title, description, complete, priority, tags, due_date, recurrence")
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
        # Special handling for 'tags' field which should be a list
        elif field == 'tags':
            # Split the value by comma or space to create a list of tags
            value = [tag.strip() for tag in value.split(',') if tag.strip()]
        # Special handling for 'due_date' field which should be validated
        elif field == 'due_date':
            if value.lower() == 'none' or value.lower() == 'null':
                value = None
            else:
                try:
                    from models.task import Task
                    Task.validate_date_format(value)
                except ValueError as e:
                    print(f"Error: {e}")
                    return
        # Special handling for 'recurrence' field which should be validated
        elif field == 'recurrence':
            if value not in ['none', 'daily', 'weekly', 'monthly']:
                print("Invalid recurrence value. Use 'none', 'daily', 'weekly', or 'monthly'.")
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

    def set_priority(self, args: list):
        """
        Set the priority of a task.

        Args:
            args (list): Arguments for the priority command [task_id, priority_level]
        """
        if len(args) != 2:
            print("Usage: priority <id> <level>")
            return

        task_id = validate_task_id(args[0])
        if task_id is None:
            print("Invalid task ID. Please provide a positive integer.")
            return

        priority_level = args[1]
        if priority_level not in ['high', 'medium', 'low']:
            print("Invalid priority level. Use 'high', 'medium', or 'low'.")
            return

        success = self.todo_list.set_priority(task_id, priority_level)
        if success:
            print(f"Task {task_id} priority set to {priority_level}.")
        else:
            print(f"Failed to set priority for task with ID {task_id}.")

    def add_tags(self, args: list):
        """
        Add tags to a task.

        Args:
            args (list): Arguments for the tag command [task_id, tag1, tag2, ...]
        """
        if len(args) < 2:
            print("Usage: tag <id> <tag1> [tag2] [tag3] ...")
            return

        task_id = validate_task_id(args[0])
        if task_id is None:
            print("Invalid task ID. Please provide a positive integer.")
            return

        tags = args[1:]  # All arguments after the task ID are tags

        success = self.todo_list.add_tags(task_id, tags)
        if success:
            print(f"Tags added to task {task_id}.")
        else:
            print(f"Failed to add tags to task with ID {task_id}.")

    def remove_tag(self, args: list):
        """
        Remove a tag from a task.

        Args:
            args (list): Arguments for the untag command [task_id, tag]
        """
        if len(args) != 2:
            print("Usage: untag <id> <tag>")
            return

        task_id = validate_task_id(args[0])
        if task_id is None:
            print("Invalid task ID. Please provide a positive integer.")
            return

        tag = args[1]

        success = self.todo_list.remove_tag(task_id, tag)
        if success:
            print(f"Tag '{tag}' removed from task {task_id}.")
        else:
            print(f"Failed to remove tag '{tag}' from task with ID {task_id}.")

    def search_tasks(self, args: list):
        """
        Search tasks by keyword.

        Args:
            args (list): Arguments for the search command [keyword]
        """
        if len(args) != 1:
            print("Usage: search <keyword>")
            return

        keyword = args[0]
        matching_tasks = self.todo_list.search_tasks(keyword)

        if not matching_tasks:
            print(f"No tasks found matching '{keyword}'.")
            # Clear current view if no matches
            self.current_view = None
            return

        print(f"Found {len(matching_tasks)} task(s) matching '{keyword}':")
        # Set current view to the search results
        self.current_view = matching_tasks
        for task in matching_tasks:
            status = "[x]" if task.complete else "[ ]"
            tags_str = " ".join([f"#{tag}" for tag in task.tags]) if task.tags else ""
            if task.description:
                if tags_str:
                    print(f"{task.id}. {status} ({task.priority}) {task.title} - {task.description} {tags_str}")
                else:
                    print(f"{task.id}. {status} ({task.priority}) {task.title} - {task.description}")
            else:
                if tags_str:
                    print(f"{task.id}. {status} ({task.priority}) {task.title} {tags_str}")
                else:
                    print(f"{task.id}. {status} ({task.priority}) {task.title}")

    def filter_tasks(self, args: list):
        """
        Filter tasks by criteria.

        Args:
            args (list): Arguments for the filter command [criteria, value]
        """
        if len(args) < 2:
            print("Usage: filter <criteria> <value>")
            print("  Criteria: status, priority, tag")
            print("  Examples: filter status complete, filter priority high, filter tag work")
            return

        criteria = args[0].lower()
        value = args[1].lower()

        if criteria == 'status':
            if value not in ['complete', 'incomplete', 'all']:
                print("Invalid status value. Use 'complete', 'incomplete', or 'all'.")
                return
            filtered_tasks = self.todo_list.filter_by_status(value)
        elif criteria == 'priority':
            if value not in ['high', 'medium', 'low', 'all']:
                print("Invalid priority value. Use 'high', 'medium', 'low', or 'all'.")
                return
            filtered_tasks = self.todo_list.filter_by_priority(value)
        elif criteria == 'tag':
            filtered_tasks = self.todo_list.filter_by_tag(value)
        else:
            print("Invalid filter criteria. Use 'status', 'priority', or 'tag'.")
            return

        if not filtered_tasks:
            print(f"No tasks found matching filter: {criteria}={value}.")
            # Clear current view if no matches
            self.current_view = None
            return

        print(f"Showing {len(filtered_tasks)} task(s) matching filter: {criteria}={value}")
        # Set current view to the filtered results
        self.current_view = filtered_tasks
        for task in filtered_tasks:
            status = "[x]" if task.complete else "[ ]"
            tags_str = " ".join([f"#{tag}" for tag in task.tags]) if task.tags else ""
            if task.description:
                if tags_str:
                    print(f"{task.id}. {status} ({task.priority}) {task.title} - {task.description} {tags_str}")
                else:
                    print(f"{task.id}. {status} ({task.priority}) {task.title} - {task.description}")
            else:
                if tags_str:
                    print(f"{task.id}. {status} ({task.priority}) {task.title} {tags_str}")
                else:
                    print(f"{task.id}. {status} ({task.priority}) {task.title}")
    
    def sort_tasks_command(self, args: list):
        """
        Sort tasks by the specified criteria.

        Args:
            args (list): Arguments for the sort command [criteria]
        """
        if len(args) != 1:
            print("Usage: sort <criteria>")
            print("  Criteria: priority, alpha, due, default")
            print("  Examples: sort priority, sort alpha, sort default")
            return

        criteria = args[0].lower()

        if criteria not in ['priority', 'alpha', 'due', 'default']:
            print("Invalid sort criteria. Use 'priority', 'alpha', 'due', or 'default'.")
            return

        # Get sorted tasks from the TodoList
        sorted_tasks = self.todo_list.sort_tasks(criteria)

        # Set current view to the sorted results
        self.current_view = sorted_tasks

        print(f"Tasks sorted by {criteria}.")

        # Display the sorted tasks
        for task in sorted_tasks:
            status = "[x]" if task.complete else "[ ]"
            tags_str = " ".join([f"#{tag}" for tag in task.tags]) if task.tags else ""
            if task.description:
                if tags_str:
                    print(f"{task.id}. {status} ({task.priority}) {task.title} - {task.description} {tags_str}")
                else:
                    print(f"{task.id}. {status} ({task.priority}) {task.title} - {task.description}")
            else:
                if tags_str:
                    print(f"{task.id}. {status} ({task.priority}) {task.title} {tags_str}")
                else:
                    print(f"{task.id}. {status} ({task.priority}) {task.title}")

    def clear_filter(self, args: list = None):
        """
        Clear any active filters and return to viewing all tasks.

        Args:
            args (list, optional): Arguments for the clear command (none expected)
        """
        self.current_view = None
        print("Filters cleared. Now showing all tasks.")

    def reset_sort(self, args: list = None):
        """
        Reset any active sort and return to default view (by ID).

        Args:
            args (list, optional): Arguments for the reset command (none expected)
        """
        self.current_view = None
        print("Sort reset. Now showing tasks in default order (by ID).")

    def upcoming_tasks(self, args: list = None):
        """
        Show tasks due today, tomorrow, or within the next 7 days.

        Args:
            args (list, optional): Arguments for the upcoming command (none expected)
        """
        print("Tasks due today:")
        today_tasks = self.todo_list.get_tasks_due_today()
        if today_tasks:
            for task in today_tasks:
                status = "[x]" if task.complete else "[ ]"
                tags_str = " ".join([f"#{tag}" for tag in task.tags]) if task.tags else ""

                # Format recurrence if not 'none'
                recurrence_str = f" [{task.recurrence}]" if task.recurrence != 'none' else ""

                if task.description:
                    if tags_str:
                        print(f"{task.id}. {status} ({task.priority}) {task.title} - {task.description} {tags_str}{recurrence_str}")
                    else:
                        print(f"{task.id}. {status} ({task.priority}) {task.title} - {task.description}{recurrence_str}")
                else:
                    if tags_str:
                        print(f"{task.id}. {status} ({task.priority}) {task.title} {tags_str}{recurrence_str}")
                    else:
                        print(f"{task.id}. {status} ({task.priority}) {task.title}{recurrence_str}")
        else:
            print("  No tasks due today.")

        print("Tasks due tomorrow:")
        tomorrow_tasks = self.todo_list.get_tasks_due_tomorrow()
        if tomorrow_tasks:
            for task in tomorrow_tasks:
                status = "[x]" if task.complete else "[ ]"
                tags_str = " ".join([f"#{tag}" for tag in task.tags]) if task.tags else ""

                # Format recurrence if not 'none'
                recurrence_str = f" [{task.recurrence}]" if task.recurrence != 'none' else ""

                if task.description:
                    if tags_str:
                        print(f"{task.id}. {status} ({task.priority}) {task.title} - {task.description} {tags_str}{recurrence_str}")
                    else:
                        print(f"{task.id}. {status} ({task.priority}) {task.title} - {task.description}{recurrence_str}")
                else:
                    if tags_str:
                        print(f"{task.id}. {status} ({task.priority}) {task.title} {tags_str}{recurrence_str}")
                    else:
                        print(f"{task.id}. {status} ({task.priority}) {task.title}{recurrence_str}")
        else:
            print("  No tasks due tomorrow.")

        print("Tasks due in next 7 days:")
        upcoming_tasks = self.todo_list.get_upcoming_tasks(7)
        # Filter out today's and tomorrow's tasks to avoid duplication
        import datetime
        today = datetime.date.today()
        tomorrow = today + datetime.timedelta(days=1)

        filtered_tasks = []
        for task in upcoming_tasks:
            if task.due_date:
                try:
                    due_date_obj = datetime.datetime.strptime(task.due_date, '%Y-%m-%d').date()
                    if due_date_obj != today and due_date_obj != tomorrow:
                        filtered_tasks.append(task)
                except ValueError:
                    continue

        if filtered_tasks:
            for task in filtered_tasks:
                status = "[x]" if task.complete else "[ ]"
                tags_str = " ".join([f"#{tag}" for tag in task.tags]) if task.tags else ""

                # Format recurrence if not 'none'
                recurrence_str = f" [{task.recurrence}]" if task.recurrence != 'none' else ""

                if task.description:
                    if tags_str:
                        print(f"{task.id}. {status} ({task.priority}) {task.title} - {task.description} Due: {task.due_date} {tags_str}{recurrence_str}")
                    else:
                        print(f"{task.id}. {status} ({task.priority}) {task.title} - {task.description} Due: {task.due_date}{recurrence_str}")
                else:
                    if tags_str:
                        print(f"{task.id}. {status} ({task.priority}) {task.title} Due: {task.due_date} {tags_str}{recurrence_str}")
                    else:
                        print(f"{task.id}. {status} ({task.priority}) {task.title} Due: {task.due_date}{recurrence_str}")
        else:
            print("  No other tasks due in the next 7 days.")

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
        print("  add \"title\" [\"description\"] [--due YYYY-MM-DD] [--recurrence daily|weekly|monthly] - Add a new task")
        print("  view - View all tasks")
        print("  mark <id> - Toggle completion status of a task")
        print("  update <id> <field> <value> - Update a task field (title, description, complete, priority, tags, due_date, recurrence)")
        print("  delete <id> - Delete a task")
        print("  priority <id> <level> - Set priority of a task (level: high, medium, low)")
        print("  tag <id> <tag1> [tag2...] - Add tags to a task")
        print("  untag <id> <tag> - Remove a tag from a task")
        print("  search <keyword> - Search tasks by keyword in title, description, or tags")
        print("  filter <criteria> <value> - Filter tasks (criteria: status, priority, tag)")
        print("  sort <criteria> - Sort tasks (criteria: priority, alpha, due, default)")
        print("  upcoming - Show tasks due today, tomorrow, or within the next 7 days")
        print("  clear - Clear any active filters and return to viewing all tasks")
        print("  reset - Reset any active sort and return to default view")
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