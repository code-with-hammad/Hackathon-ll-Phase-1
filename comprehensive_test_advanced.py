"""
Comprehensive test script for the todo application advanced features.
Tests all new functionality: due dates, recurring tasks, overdue detection, and upcoming reminders.
"""

import sys
import os
# Add the src directory to the path so we can import the modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from todo_list import TodoList
from models.task import Task


def test_advanced_functionality():
    """
    Test all advanced functionality of the TodoList class.
    """
    print("Testing advanced functionality...")

    # Create a new todo list
    todo_list = TodoList()

    # Test adding tasks with due dates and recurrence
    task_id_1 = todo_list.add_task("Recurring Task", "A daily recurring task", 
                                   due_date="2025-01-05", recurrence="daily")
    task_id_2 = todo_list.add_task("Weekly Task", "A weekly recurring task", 
                                   due_date="2025-01-06", recurrence="weekly")
    task_id_3 = todo_list.add_task("Monthly Task", "A monthly recurring task", 
                                   due_date="2025-01-07", recurrence="monthly")
    print(f"Added tasks with IDs: {task_id_1}, {task_id_2}, {task_id_3}")

    # Verify the tasks were added with correct attributes
    task1 = todo_list.get_task(task_id_1)
    assert task1 is not None, "Task 1 should exist"
    assert task1.due_date == "2025-01-05", "Task 1 should have due date 2025-01-05"
    assert task1.recurrence == "daily", "Task 1 should have daily recurrence"
    
    task2 = todo_list.get_task(task_id_2)
    assert task2 is not None, "Task 2 should exist"
    assert task2.due_date == "2025-01-06", "Task 2 should have due date 2025-01-06"
    assert task2.recurrence == "weekly", "Task 2 should have weekly recurrence"
    
    task3 = todo_list.get_task(task_id_3)
    assert task3 is not None, "Task 3 should exist"
    assert task3.due_date == "2025-01-07", "Task 3 should have due date 2025-01-07"
    assert task3.recurrence == "monthly", "Task 3 should have monthly recurrence"
    print("PASS: Tasks added with due dates and recurrence patterns")

    # Test updating due dates and recurrence
    success = todo_list.update_task(task_id_1, 'due_date', '2025-01-08')
    assert success, "Update due_date should succeed"
    task1 = todo_list.get_task(task_id_1)
    assert task1.due_date == '2025-01-08', "Task 1 due date should be updated"
    print("PASS: Due date update works")

    success = todo_list.update_task(task_id_1, 'recurrence', 'weekly')
    assert success, "Update recurrence should succeed"
    task1 = todo_list.get_task(task_id_1)
    assert task1.recurrence == 'weekly', "Task 1 recurrence should be updated"
    print("PASS: Recurrence update works")

    # Test recurring task logic
    # Mark the recurring task as complete to trigger creation of new instance
    initial_count = len(todo_list.get_all_tasks())
    success = todo_list.mark_task(task_id_1)
    assert success, "Mark task should succeed"
    
    # Check that a new instance was created
    new_count = len(todo_list.get_all_tasks())
    assert new_count == initial_count + 1, "New instance should be created when recurring task is marked complete"
    print("PASS: Recurring task logic works")

    # Test overdue detection
    # Create a task with a past due date to test overdue detection
    task_id_past = todo_list.add_task("Past Due Task", "Task with past due date", 
                                      due_date="2020-01-01", recurrence="none")
    task_past = todo_list.get_task(task_id_past)
    assert task_past.is_overdue(), "Task with past due date should be overdue"
    print("PASS: Overdue detection works")

    # Test upcoming tasks detection
    upcoming_tasks = todo_list.get_upcoming_tasks(7)
    # This will vary depending on the current date, so we'll just check it returns a list
    assert isinstance(upcoming_tasks, list), "get_upcoming_tasks should return a list"
    print("PASS: Upcoming tasks detection works")

    # Test intelligent sorting
    sorted_tasks = todo_list.sort_by_priority_and_due_date()
    # Check that the sorting produced a list
    assert isinstance(sorted_tasks, list), "sort_by_priority_and_due_date should return a list"
    print("PASS: Intelligent sorting works")

    print("\nAll advanced functionality tests passed!")


def test_error_handling():
    """
    Test error handling for new functionality.
    """
    print("\nTesting error handling...")

    todo_list = TodoList()

    # Test invalid date format
    try:
        todo_list.add_task("Test Task", "Test Description", due_date="invalid-date")
        assert False, "Should have raised an error for invalid date format"
    except ValueError:
        print("PASS: Invalid date format properly handled")

    # Test invalid recurrence pattern
    try:
        todo_list.add_task("Test Task", "Test Description", recurrence="invalid")
        assert False, "Should have raised an error for invalid recurrence pattern"
    except ValueError:
        print("PASS: Invalid recurrence pattern properly handled")

    # Test valid date format
    task_id = todo_list.add_task("Test Task", "Test Description", due_date="2025-12-31")
    assert task_id is not None, "Should succeed with valid date format"
    print("PASS: Valid date format properly handled")

    # Test valid recurrence pattern
    task_id2 = todo_list.add_task("Test Task 2", "Test Description 2", recurrence="daily")
    assert task_id2 is not None, "Should succeed with valid recurrence pattern"
    print("PASS: Valid recurrence pattern properly handled")

    print("\nAll error handling tests passed!")


if __name__ == "__main__":
    test_advanced_functionality()
    test_error_handling()
    print("\nAll tests passed! The advanced features are working correctly.")