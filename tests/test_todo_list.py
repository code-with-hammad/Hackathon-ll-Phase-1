"""
Integration tests for the TodoList class, specifically for adding tasks.
"""

import unittest
import sys
import os
# Add the src directory to the path so we can import the modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from todo_list import TodoList


class TestTodoList(unittest.TestCase):
    """
    Integration tests for the TodoList class.
    """
    
    def setUp(self):
        """
        Set up a fresh TodoList instance for each test.
        """
        self.todo_list = TodoList()
    
    def test_add_task(self):
        """
        Test adding a new task to the list.
        """
        task_id = self.todo_list.add_task("Test Title", "Test Description")
        
        # Check that the task was added with the correct ID
        self.assertEqual(task_id, 1)
        
        # Check that the task exists in the list
        task = self.todo_list.get_task(1)
        self.assertIsNotNone(task)
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Title")
        self.assertEqual(task.description, "Test Description")
        self.assertFalse(task.complete)
    
    def test_add_task_without_description(self):
        """
        Test adding a task without a description.
        """
        task_id = self.todo_list.add_task("Test Title")
        
        # Check that the task was added with the correct ID
        self.assertEqual(task_id, 1)
        
        # Check that the task exists in the list with an empty description
        task = self.todo_list.get_task(1)
        self.assertIsNotNone(task)
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Title")
        self.assertEqual(task.description, "")
        self.assertFalse(task.complete)
    
    def test_add_multiple_tasks(self):
        """
        Test adding multiple tasks and checking that IDs increment correctly.
        """
        # Add first task
        id1 = self.todo_list.add_task("First Task", "Description 1")
        self.assertEqual(id1, 1)
        
        # Add second task
        id2 = self.todo_list.add_task("Second Task", "Description 2")
        self.assertEqual(id2, 2)
        
        # Add third task
        id3 = self.todo_list.add_task("Third Task", "Description 3")
        self.assertEqual(id3, 3)
        
        # Verify all tasks exist with correct IDs
        task1 = self.todo_list.get_task(1)
        self.assertIsNotNone(task1)
        self.assertEqual(task1.title, "First Task")
        
        task2 = self.todo_list.get_task(2)
        self.assertIsNotNone(task2)
        self.assertEqual(task2.title, "Second Task")
        
        task3 = self.todo_list.get_task(3)
        self.assertIsNotNone(task3)
        self.assertEqual(task3.title, "Third Task")
    
    def test_get_all_tasks(self):
        """
        Test retrieving all tasks from the list.
        """
        # Add some tasks
        self.todo_list.add_task("Task 1", "Description 1")
        self.todo_list.add_task("Task 2", "Description 2")
        self.todo_list.add_task("Task 3", "Description 3")
        
        # Get all tasks
        all_tasks = self.todo_list.get_all_tasks()
        
        # Verify we have 3 tasks
        self.assertEqual(len(all_tasks), 3)
        
        # Verify each task is correct
        titles = [task.title for task in all_tasks]
        self.assertIn("Task 1", titles)
        self.assertIn("Task 2", titles)
        self.assertIn("Task 3", titles)


if __name__ == '__main__':
    unittest.main()