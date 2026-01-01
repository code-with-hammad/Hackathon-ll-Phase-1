"""
Test script to verify backward compatibility with existing commands.
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from todo_list import TodoList


def test_backward_compatibility():
    """
    Test that existing functionality still works after the upgrade.
    """
    print("Testing backward compatibility...")
    
    # Create a TodoList directly to test basic functionality
    todo_list = TodoList()
    
    # Test adding a task (existing functionality)
    task_id = todo_list.add_task("Test backward compatibility", "This is a test task")
    print(f"Added task with ID: {task_id}")
    
    # Verify the task was added
    task = todo_list.get_task(task_id)
    assert task is not None, "Task should exist"
    assert task.title == "Test backward compatibility", "Task title should match"
    assert task.description == "This is a test task", "Task description should match"
    print("PASS: Basic task addition works")
    
    # Test viewing all tasks (existing functionality)
    all_tasks = todo_list.get_all_tasks()
    assert len(all_tasks) == 1, "Should have one task"
    print("PASS: Task retrieval works")
    
    # Test marking task as complete (existing functionality)
    success = todo_list.mark_task(task_id)
    assert success, "Mark task should succeed"
    
    task = todo_list.get_task(task_id)
    assert task.complete, "Task should be marked as complete"
    print("PASS: Task marking works")
    
    # Test updating task (existing functionality)
    success = todo_list.update_task(task_id, 'title', 'Updated Test Task')
    assert success, "Update task should succeed"
    
    task = todo_list.get_task(task_id)
    assert task.title == 'Updated Test Task', "Task title should be updated"
    print("PASS: Task update works")
    
    # Test deleting task (existing functionality)
    success = todo_list.delete_task(task_id)
    assert success, "Delete task should succeed"
    
    task = todo_list.get_task(task_id)
    assert task is None, "Task should be deleted"
    print("PASS: Task deletion works")
    
    print("\nAll backward compatibility tests passed!")


if __name__ == "__main__":
    test_backward_compatibility()