"""
Comprehensive test script to verify all functionality of the todo application.
"""

import sys
import os
# Add the src directory to the path so we can import the modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from todo_list import TodoList
from models.task import Task
from parser import parse_command, validate_task_id


def test_comprehensive_functionality():
    """
    Test all functionality of the TodoList class.
    """
    print("Testing comprehensive functionality...")

    # Create a new todo list
    todo_list = TodoList()

    # Test adding tasks
    task_id_1 = todo_list.add_task("Test Task 1", "This is the first test task")
    task_id_2 = todo_list.add_task("Test Task 2", "This is the second test task")
    print(f"Added tasks with IDs: {task_id_1}, {task_id_2}")

    # Verify the tasks were added
    task1 = todo_list.get_task(task_id_1)
    assert task1 is not None, "Task 1 should exist"
    assert task1.title == "Test Task 1", "Task 1 title should match"
    assert task1.description == "This is the first test task", "Task 1 description should match"
    assert not task1.complete, "Task 1 should be incomplete by default"
    
    task2 = todo_list.get_task(task_id_2)
    assert task2 is not None, "Task 2 should exist"
    assert task2.title == "Test Task 2", "Task 2 title should match"
    assert task2.description == "This is the second test task", "Task 2 description should match"
    assert not task2.complete, "Task 2 should be incomplete by default"
    print("PASS: Tasks added and verified")

    # Test viewing all tasks
    all_tasks = todo_list.get_all_tasks()
    assert len(all_tasks) == 2, "Should have two tasks"
    print("PASS: Task retrieval works")

    # Test marking task as complete
    success = todo_list.mark_task(task_id_1)
    assert success, "Mark task should succeed"

    task1 = todo_list.get_task(task_id_1)
    assert task1.complete, "Task 1 should be marked as complete"
    print("PASS: Task marking works")

    # Test marking task as incomplete again
    success = todo_list.mark_task(task_id_1)
    assert success, "Mark task should succeed"

    task1 = todo_list.get_task(task_id_1)
    assert not task1.complete, "Task 1 should be marked as incomplete"
    print("PASS: Task unmarking works")

    # Test updating task title
    success = todo_list.update_task(task_id_1, 'title', 'Updated Test Task 1')
    assert success, "Update task title should succeed"

    task1 = todo_list.get_task(task_id_1)
    assert task1.title == 'Updated Test Task 1', "Task 1 title should be updated"
    print("PASS: Task title update works")

    # Test updating task description
    success = todo_list.update_task(task_id_1, 'description', 'Updated description for task 1')
    assert success, "Update task description should succeed"

    task1 = todo_list.get_task(task_id_1)
    assert task1.description == 'Updated description for task 1', "Task 1 description should be updated"
    print("PASS: Task description update works")

    # Test updating task completion status
    success = todo_list.update_task(task_id_1, 'complete', True)
    assert success, "Update task completion should succeed"

    task1 = todo_list.get_task(task_id_1)
    assert task1.complete, "Task 1 should be marked as complete"
    print("PASS: Task completion update works")

    # Test deleting task
    success = todo_list.delete_task(task_id_2)
    assert success, "Delete task should succeed"

    task2 = todo_list.get_task(task_id_2)
    assert task2 is None, "Task 2 should be deleted"
    
    # Verify task 1 still exists
    task1 = todo_list.get_task(task_id_1)
    assert task1 is not None, "Task 1 should still exist"
    print("PASS: Task deletion works")

    # Test parser functionality
    command, args = parse_command('add "My New Task" "With a description"')
    assert command == 'add', "Command should be 'add'"
    assert args == ['My New Task', 'With a description'], "Arguments should be parsed correctly"
    print("PASS: Command parsing works")

    # Test task ID validation
    valid_id = validate_task_id('5')
    assert valid_id == 5, "Valid ID should be converted to integer"
    
    invalid_id = validate_task_id('-1')
    assert invalid_id is None, "Invalid ID (negative) should return None"
    
    invalid_id = validate_task_id('abc')
    assert invalid_id is None, "Invalid ID (non-numeric) should return None"
    print("PASS: Task ID validation works")

    print("\nAll comprehensive tests passed!")


def test_error_conditions():
    """
    Test error conditions and edge cases.
    """
    print("\nTesting error conditions...")

    todo_list = TodoList()

    # Add a task to work with
    task_id = todo_list.add_task("Test Task", "Description")

    # Test updating invalid field
    success = todo_list.update_task(task_id, 'invalid_field', 'value')
    assert not success, "Updating invalid field should fail"
    print("PASS: Invalid field update rejected")

    # Test updating non-existent task
    success = todo_list.update_task(999, 'title', 'New Title')
    assert not success, "Updating non-existent task should fail"
    print("PASS: Non-existent task update rejected")

    # Test deleting non-existent task
    success = todo_list.delete_task(999)
    assert not success, "Deleting non-existent task should fail"
    print("PASS: Non-existent task deletion rejected")

    # Test marking non-existent task
    success = todo_list.mark_task(999)
    assert not success, "Marking non-existent task should fail"
    print("PASS: Non-existent task marking rejected")

    # Test getting non-existent task
    task = todo_list.get_task(999)
    assert task is None, "Getting non-existent task should return None"
    print("PASS: Non-existent task retrieval handled correctly")

    print("All error condition tests passed!")


if __name__ == "__main__":
    test_comprehensive_functionality()
    test_error_conditions()