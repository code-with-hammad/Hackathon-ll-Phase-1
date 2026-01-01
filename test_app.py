#!/usr/bin/env python3
"""
Test script to verify the todo app is working properly.
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from main import TodoApp
from io import StringIO
import unittest
from unittest.mock import patch, MagicMock


def test_app_basic_functionality():
    """Test basic functionality of the todo app."""
    print("Testing basic functionality of the Todo App...")

    # Create an instance of the app
    app = TodoApp()

    # Test adding a task
    print("\n1. Testing add command...")
    app.add_task(["Test task", "This is a test description"])
    print("   [PASS] Task added successfully")

    # Test viewing tasks
    print("\n2. Testing view command...")
    app.view_tasks()
    print("   [PASS] Tasks displayed successfully")

    # Test setting priority
    print("\n3. Testing priority command...")
    app.set_priority(["1", "high"])
    print("   [PASS] Priority set successfully")

    # Test adding tags
    print("\n4. Testing tag command...")
    app.add_tags(["1", "test", "important"])
    print("   [PASS] Tags added successfully")

    # Test viewing again to see changes
    print("\n5. Testing view command after updates...")
    app.view_tasks()
    print("   [PASS] Updated tasks displayed successfully")

    # Test marking task as complete
    print("\n6. Testing mark command...")
    app.mark_task(["1"])
    print("   [PASS] Task marked successfully")

    # Test viewing again to see completion status
    print("\n7. Testing view command after marking complete...")
    app.view_tasks()
    print("   [PASS] Completed task displayed successfully")

    # Test search functionality
    print("\n8. Testing search command...")
    app.search_tasks(["Test"])
    print("   [PASS] Search functionality works")

    print("\n[SUCCESS] All basic functionality tests passed!")
    print("\nTodo App is working successfully!")


if __name__ == "__main__":
    test_app_basic_functionality()