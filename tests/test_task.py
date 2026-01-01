"""
Unit tests for the Task class.
"""

import unittest
import sys
import os
# Add the src directory to the path so we can import the modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from models.task import Task


class TestTask(unittest.TestCase):
    """
    Unit tests for the Task class.
    """
    
    def test_task_creation(self):
        """
        Test creating a new task with valid parameters.
        """
        task = Task(1, "Test Title", "Test Description", False)
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Title")
        self.assertEqual(task.description, "Test Description")
        self.assertEqual(task.complete, False)
    
    def test_task_creation_defaults(self):
        """
        Test creating a new task with default parameters.
        """
        task = Task(1, "Test Title")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Title")
        self.assertEqual(task.description, "")
        self.assertEqual(task.complete, False)
    
    def test_task_completion_toggle(self):
        """
        Test toggling the completion status of a task.
        """
        task = Task(1, "Test Title")
        self.assertFalse(task.complete)
        
        task.complete = True
        self.assertTrue(task.complete)
    
    def test_task_string_representation(self):
        """
        Test the string representation of a task.
        """
        task = Task(1, "Test Title", "Test Description", False)
        expected = "[ ] 1. (medium) Test Title - Test Description"
        self.assertEqual(str(task), expected)

        task.complete = True
        expected = "[x] 1. (medium) Test Title - Test Description"
        self.assertEqual(str(task), expected)
    
    def test_task_empty_title_error(self):
        """
        Test that creating a task with an empty title raises an error.
        """
        with self.assertRaises(ValueError):
            Task(1, "")
        
        with self.assertRaises(ValueError):
            Task(1, "   ")  # Only whitespace
    
    def test_task_to_dict(self):
        """
        Test converting a task to a dictionary representation.
        """
        task = Task(1, "Test Title", "Test Description", True)
        expected_dict = {
            "id": 1,
            "title": "Test Title",
            "description": "Test Description",
            "complete": True,
            "priority": "medium",
            "tags": [],
            "due_date": None,
            "recurrence": "none"
        }
        self.assertEqual(task.to_dict(), expected_dict)


if __name__ == '__main__':
    unittest.main()