"""
Simple test script to verify the todo application functionality.
"""

import sys
import os
# Add the src directory to the path so we can import the modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from todo_list import TodoList


def test_basic_functionality():
    """
    Test the basic functionality of the TodoList class.
    """
    print("Testing basic functionality...")
    
    # Create a new todo list
    todo_list = TodoList()
    
    # Test adding a task
    task_id = todo_list.add_task("Test Task", "This is a test task")
    print(f"Added task with ID: {task_id}")
    
    # Verify the task was added
    task = todo_list.get_task(task_id)
    assert task is not None, "Task should exist"
    assert task.title == "Test Task", "Task title should match"
    assert task.description == "This is a test task", "Task description should match"
    assert not task.complete, "Task should be incomplete by default"
    print("PASS: Task added and verified")

    # Test viewing all tasks
    all_tasks = todo_list.get_all_tasks()
    assert len(all_tasks) == 1, "Should have one task"
    print("PASS: Task retrieval works")

    # Test marking task as complete
    success = todo_list.mark_task(task_id)
    assert success, "Mark task should succeed"

    task = todo_list.get_task(task_id)
    assert task.complete, "Task should be marked as complete"
    print("PASS: Task marking works")

    # Test updating task
    success = todo_list.update_task(task_id, 'title', 'Updated Test Task')
    assert success, "Update task should succeed"

    task = todo_list.get_task(task_id)
    assert task.title == 'Updated Test Task', "Task title should be updated"
    print("PASS: Task update works")

    # Test deleting task
    success = todo_list.delete_task(task_id)
    assert success, "Delete task should succeed"

    task = todo_list.get_task(task_id)
    assert task is None, "Task should be deleted"
    print("PASS: Task deletion works")

    print("\nAll tests passed!")


if __name__ == "__main__":
    test_basic_functionality()