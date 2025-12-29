"""
Integration tests for the CLI application
Tests the integration between CLI interface and task service
"""
import unittest
import io
import sys
from unittest.mock import patch, MagicMock
from src.cli.todo_app import TodoApp


class TestCliIntegration(unittest.TestCase):
    def setUp(self):
        """Set up a fresh TodoApp instance for each test"""
        self.app = TodoApp()

    def test_add_task_integration(self):
        """Test adding a task through the CLI interface"""
        # Mock user input for title and description
        with patch('builtins.input', side_effect=['Test Title', 'Test Description']):
            # Capture printed output
            captured_output = io.StringIO()
            sys.stdout = captured_output

            self.app.add_task()

            # Restore stdout
            sys.stdout = sys.__stdout__

            output = captured_output.getvalue()

            # Check that the task was added successfully
            self.assertIn("Task added:", output)
            self.assertIn("Test Title", output)

            # Check that the task exists in the service
            tasks = self.app.task_service.get_all_tasks()
            self.assertEqual(len(tasks), 1)
            self.assertEqual(tasks[0].title, 'Test Title')
            self.assertEqual(tasks[0].description, 'Test Description')

    def test_add_task_empty_title_retry(self):
        """Test that CLI prompts again when title is empty"""
        # Mock user input with empty title first, then valid title
        with patch('builtins.input', side_effect=['', 'Valid Title', 'Test Description']):
            # Capture printed output
            captured_output = io.StringIO()
            sys.stdout = captured_output

            self.app.add_task()

            # Restore stdout
            sys.stdout = sys.__stdout__

            output = captured_output.getvalue()

            # Check that the error message was shown and task was eventually added
            self.assertIn("Title cannot be empty", output)
            self.assertIn("Task added:", output)
            self.assertIn("Valid Title", output)

    def test_view_tasks_integration(self):
        """Test viewing tasks through the CLI interface"""
        # Add a task first
        self.app.task_service.add_task("Test Task", "Test Description")

        # Capture printed output
        captured_output = io.StringIO()
        sys.stdout = captured_output

        self.app.view_tasks()

        # Restore stdout
        sys.stdout = sys.__stdout__

        output = captured_output.getvalue()

        # Check that the task is displayed
        self.assertIn("Test Task", output)
        self.assertIn("Test Description", output)
        self.assertIn("Incomplete", output)

    def test_view_tasks_empty_integration(self):
        """Test viewing tasks when no tasks exist"""
        # Capture printed output
        captured_output = io.StringIO()
        sys.stdout = captured_output

        self.app.view_tasks()

        # Restore stdout
        sys.stdout = sys.__stdout__

        output = captured_output.getvalue()

        # Check that the empty message is displayed
        self.assertIn("No tasks found", output)

    def test_update_task_integration(self):
        """Test updating a task through the CLI interface"""
        # Add a task first
        original_task = self.app.task_service.add_task("Original Title", "Original Description")

        # Mock user input for task ID, new title, and new description
        with patch('builtins.input', side_effect=[str(original_task.id), 'Updated Title', 'Updated Description']):
            # Capture printed output
            captured_output = io.StringIO()
            sys.stdout = captured_output

            self.app.update_task()

            # Restore stdout
            sys.stdout = sys.__stdout__

            output = captured_output.getvalue()

            # Check that the task was updated successfully
            self.assertIn("Task updated:", output)
            self.assertIn("Updated Title", output)

            # Check that the task was actually updated in the service
            updated_task = self.app.task_service.get_task_by_id(original_task.id)
            self.assertEqual(updated_task.title, 'Updated Title')
            self.assertEqual(updated_task.description, 'Updated Description')

    def test_update_task_not_found_integration(self):
        """Test updating a non-existent task through the CLI interface"""
        # Mock user input for non-existent task ID
        with patch('builtins.input', side_effect=['999']):
            # Capture printed output
            captured_output = io.StringIO()
            sys.stdout = captured_output

            self.app.update_task()

            # Restore stdout
            sys.stdout = sys.__stdout__

            output = captured_output.getvalue()

            # Check that the error message was displayed
            self.assertIn("Task ID not found", output)

    def test_delete_task_integration(self):
        """Test deleting a task through the CLI interface"""
        # Add a task first
        task_to_delete = self.app.task_service.add_task("Task to Delete", "Description")

        # Mock user input for task ID
        with patch('builtins.input', side_effect=[str(task_to_delete.id)]):
            # Capture printed output
            captured_output = io.StringIO()
            sys.stdout = captured_output

            self.app.delete_task()

            # Restore stdout
            sys.stdout = sys.__stdout__

            output = captured_output.getvalue()

            # Check that the deletion confirmation was displayed
            self.assertIn("Task deleted:", output)
            self.assertIn("Task to Delete", output)

            # Check that the task no longer exists in the service
            self.assertIsNone(self.app.task_service.get_task_by_id(task_to_delete.id))

    def test_delete_task_not_found_integration(self):
        """Test deleting a non-existent task through the CLI interface"""
        # Mock user input for non-existent task ID
        with patch('builtins.input', side_effect=['999']):
            # Capture printed output
            captured_output = io.StringIO()
            sys.stdout = captured_output

            self.app.delete_task()

            # Restore stdout
            sys.stdout = sys.__stdout__

            output = captured_output.getvalue()

            # Check that the error message was displayed
            self.assertIn("Task ID not found", output)

    def test_toggle_task_status_integration(self):
        """Test toggling task status through the CLI interface"""
        # Add a task first (initially incomplete)
        task_to_toggle = self.app.task_service.add_task("Task to Toggle", "Description")
        self.assertFalse(task_to_toggle.completed)

        # Mock user input for task ID
        with patch('builtins.input', side_effect=[str(task_to_toggle.id)]):
            # Capture printed output
            captured_output = io.StringIO()
            sys.stdout = captured_output

            self.app.toggle_task_status()

            # Restore stdout
            sys.stdout = sys.__stdout__

            output = captured_output.getvalue()

            # Check that the status change was confirmed
            self.assertIn("marked Complete", output)

            # Check that the task status was actually updated in the service
            updated_task = self.app.task_service.get_task_by_id(task_to_toggle.id)
            self.assertTrue(updated_task.completed)

    def test_toggle_task_status_not_found_integration(self):
        """Test toggling status of non-existent task through the CLI interface"""
        # Mock user input for non-existent task ID
        with patch('builtins.input', side_effect=['999']):
            # Capture printed output
            captured_output = io.StringIO()
            sys.stdout = captured_output

            self.app.toggle_task_status()

            # Restore stdout
            sys.stdout = sys.__stdout__

            output = captured_output.getvalue()

            # Check that the error message was displayed
            self.assertIn("Task ID not found", output)


if __name__ == '__main__':
    unittest.main()