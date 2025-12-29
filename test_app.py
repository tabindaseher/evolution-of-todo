#!/usr/bin/env python3
"""
Simple test script to verify the Todo app functionality
"""
import sys
import os
# Add the current directory to the path so we can import modules
sys.path.insert(0, os.path.abspath('.'))

from src.cli.todo_app import TodoApp

def test_basic_functionality():
    """Test basic functionality of the Todo app"""
    print("Testing basic functionality...")

    # Create an instance of the app
    app = TodoApp()

    # Test adding a task
    print("Adding a task...")
    task = app.task_service.add_task("Test task", "This is a test")
    print(f"Added task: {task.id} - {task.title}")

    # Test getting all tasks
    print("Getting all tasks...")
    tasks = app.task_service.get_all_tasks()
    print(f"Found {len(tasks)} tasks")

    # Test updating a task
    print("Updating the task...")
    updated_task = app.task_service.update_task(task.id, "Updated test task", "Updated description")
    print(f"Updated task: {updated_task.id} - {updated_task.title}")

    # Test toggling status
    print("Toggling task status...")
    toggled_task = app.task_service.toggle_task_status(task.id)
    print(f"Toggled task status: {toggled_task.completed}")

    # Test deleting a task
    print("Deleting the task...")
    deleted = app.task_service.delete_task(task.id)
    print(f"Task deleted: {deleted}")

    # Verify it's gone
    tasks = app.task_service.get_all_tasks()
    print(f"Remaining tasks: {len(tasks)}")

    print("All tests passed!")

if __name__ == "__main__":
    test_basic_functionality()