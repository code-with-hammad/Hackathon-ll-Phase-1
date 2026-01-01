"""
Comprehensive test script for the todo application intermediate upgrade.
Tests all new functionality: priorities, tags, search, filter, and sort.
"""

import sys
import os
# Add the src directory to the path so we can import the modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from main import TodoApp
from todo_list import TodoList


def test_comprehensive_functionality():
    """
    Test all new functionality of the TodoList class.
    """
    print("Testing comprehensive functionality...")

    # Create a new todo list
    todo_list = TodoList()

    # Test adding tasks with priority and tags
    task_id_1 = todo_list.add_task("Test Task 1", "Description 1", priority="high", tags=["work", "urgent"])
    task_id_2 = todo_list.add_task("Test Task 2", "Description 2", priority="medium", tags=["personal"])
    task_id_3 = todo_list.add_task("Test Task 3", "Description 3", priority="low", tags=["work"])
    print(f"Added tasks with IDs: {task_id_1}, {task_id_2}, {task_id_3}")

    # Verify the tasks were added with correct attributes
    task1 = todo_list.get_task(task_id_1)
    assert task1 is not None, "Task 1 should exist"
    assert task1.priority == "high", "Task 1 should have high priority"
    assert "work" in task1.tags and "urgent" in task1.tags, "Task 1 should have work and urgent tags"
    
    task2 = todo_list.get_task(task_id_2)
    assert task2 is not None, "Task 2 should exist"
    assert task2.priority == "medium", "Task 2 should have medium priority"
    assert "personal" in task2.tags, "Task 2 should have personal tag"
    
    task3 = todo_list.get_task(task_id_3)
    assert task3 is not None, "Task 3 should exist"
    assert task3.priority == "low", "Task 3 should have low priority"
    assert "work" in task3.tags, "Task 3 should have work tag"
    print("PASS: Tasks added with priority and tags")

    # Test updating priority
    success = todo_list.update_task(task_id_2, 'priority', 'high')
    assert success, "Update priority should succeed"
    task2 = todo_list.get_task(task_id_2)
    assert task2.priority == 'high', "Task 2 priority should be updated to high"
    print("PASS: Priority update works")

    # Test updating tags
    success = todo_list.update_task(task_id_1, 'tags', ['work', 'important', 'review'])
    assert success, "Update tags should succeed"
    task1 = todo_list.get_task(task_id_1)
    assert 'important' in task1.tags, "Task 1 should have important tag"
    assert 'review' in task1.tags, "Task 1 should have review tag"
    print("PASS: Tags update works")

    # Test adding tags
    success = todo_list.add_tags(task_id_3, ['review', 'later'])
    assert success, "Add tags should succeed"
    task3 = todo_list.get_task(task_id_3)
    assert 'review' in task3.tags, "Task 3 should have review tag"
    assert 'later' in task3.tags, "Task 3 should have later tag"
    print("PASS: Add tags works")

    # Test removing tags
    # After updating tags to ['work', 'important', 'review'], we can remove 'work'
    success = todo_list.remove_tag(task_id_1, 'work')
    assert success, "Remove tag should succeed"
    task1 = todo_list.get_task(task_id_1)
    assert 'work' not in task1.tags, "Task 1 should not have work tag anymore"
    print("PASS: Remove tag works")

    # Test search functionality
    results = todo_list.search_tasks("Test")
    assert len(results) == 3, "Should find 3 tasks with 'Test'"
    results = todo_list.search_tasks("Description 2")
    assert len(results) == 1, "Should find 1 task with 'Description 2'"
    results = todo_list.search_tasks("work")
    # Search looks for "work" in title, description, or tags
    # task_id_3 has "work" in its tags, so it should be found
    # No task has "work" in its title or description
    assert len(results) == 1, "Should find 1 task with 'work' in tags"
    print("PASS: Search functionality works")

    # Test filter by status
    todo_list.mark_task(task_id_1)  # Mark task 1 as complete
    completed_tasks = todo_list.filter_by_status('complete')
    assert len(completed_tasks) == 1, "Should have 1 completed task"
    incomplete_tasks = todo_list.filter_by_status('incomplete')
    assert len(incomplete_tasks) == 2, "Should have 2 incomplete tasks"
    print("PASS: Filter by status works")

    # Test filter by priority
    high_priority_tasks = todo_list.filter_by_priority('high')
    assert len(high_priority_tasks) == 2, "Should have 2 high priority tasks"
    low_priority_tasks = todo_list.filter_by_priority('low')
    assert len(low_priority_tasks) == 1, "Should have 1 low priority task"
    print("PASS: Filter by priority works")

    # Test filter by tag
    work_tasks = todo_list.filter_by_tag('work')
    # After removing 'work' tag from task 1, only task 3 should have 'work' tag
    assert len(work_tasks) == 1, "Should have 1 task with 'work' tag (task 3)"
    personal_tasks = todo_list.filter_by_tag('personal')
    # Task 2 still has 'personal' tag, even though its priority was changed
    assert len(personal_tasks) == 1, "Should have 1 task with 'personal' tag (task 2)"
    print("PASS: Filter by tag works")

    # Test combined filtering
    high_work_tasks = todo_list.filter_tasks(priority='high', tag='work')
    # task_id_1 is high priority but doesn't have 'work' tag
    # task_id_2 is high priority but doesn't have 'work' tag
    # task_id_3 has 'work' tag but is not high priority
    assert len(high_work_tasks) == 0, "Should have 0 tasks that are high priority and have work tag"
    print("PASS: Combined filtering works")

    # Test sorting by priority
    sorted_tasks = todo_list.sort_by_priority()
    # High priority should come first
    assert sorted_tasks[0].priority == 'high', "First task should be high priority"
    assert sorted_tasks[-1].priority == 'low', "Last task should be low priority"
    print("PASS: Sort by priority works")

    # Test sorting alphabetically
    sorted_tasks = todo_list.sort_alphabetically()
    titles = [task.title for task in sorted_tasks]
    expected_order = ["Test Task 1", "Test Task 2", "Test Task 3"]
    assert titles == expected_order, f"Titles should be in order {expected_order}, got {titles}"
    print("PASS: Sort alphabetically works")

    # Test general sort function
    sorted_tasks = todo_list.sort_tasks('priority')
    assert sorted_tasks[0].priority == 'high', "First task should be high priority"
    
    sorted_tasks = todo_list.sort_tasks('alpha')
    titles = [task.title for task in sorted_tasks]
    assert titles == expected_order, f"Titles should be in order {expected_order}, got {titles}"
    
    sorted_tasks = todo_list.sort_tasks('default')
    ids = [task.id for task in sorted_tasks]
    assert ids == [1, 2, 3], f"IDs should be in order [1, 2, 3], got {ids}"
    print("PASS: General sort function works")

    print("\nAll comprehensive tests passed!")


def test_app_integration():
    """
    Test the TodoApp integration with new commands.
    """
    print("\nTesting app integration...")
    
    # Create a TodoApp instance
    app = TodoApp()
    
    # Test adding a task with priority and tags through the app interface
    # (This simulates what would happen when a user types commands)
    
    # Add a task
    app.add_task(["New Task", "A new task to test"])
    tasks = app.todo_list.get_all_tasks()
    assert len(tasks) == 1, "Should have 1 task"
    print("PASS: App task addition works")
    
    # Set priority
    app.set_priority(["1", "high"])
    task = app.todo_list.get_task(1)
    assert task.priority == "high", "Task should have high priority"
    print("PASS: App priority setting works")
    
    # Add tags
    app.add_tags(["1", "test", "important"])
    task = app.todo_list.get_task(1)
    assert "test" in task.tags and "important" in task.tags, "Task should have test and important tags"
    print("PASS: App tag addition works")
    
    # Remove tag
    app.remove_tag(["1", "important"])
    task = app.todo_list.get_task(1)
    assert "important" not in task.tags, "Task should not have important tag"
    print("PASS: App tag removal works")
    
    print("All app integration tests passed!")


if __name__ == "__main__":
    test_comprehensive_functionality()
    test_app_integration()
    print("\nAll tests passed! The intermediate upgrade is working correctly.")