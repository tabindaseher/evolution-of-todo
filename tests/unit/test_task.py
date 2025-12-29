"""
Unit tests for Task class
Tests all core functionality of the Task model
"""
import unittest
from src.models.task import Task


class TestTask(unittest.TestCase):
    def test_task_creation_success(self):
        """Test creating a task with valid parameters"""
        task_id = 1
        title = "Test Task"
        description = "Test Description"
        completed = False

        task = Task(task_id, title, description, completed)

        self.assertEqual(task.id, task_id)
        self.assertEqual(task.title, title)
        self.assertEqual(task.description, description)
        self.assertEqual(task.completed, completed)

    def test_task_creation_with_defaults(self):
        """Test creating a task with default values"""
        task = Task(1, "Test Task")

        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Task")
        self.assertEqual(task.description, "")  # Should default to empty string
        self.assertFalse(task.completed)  # Should default to False

    def test_task_creation_empty_title_raises_error(self):
        """Test that creating a task with empty title raises ValueError"""
        with self.assertRaises(ValueError):
            Task(1, "")

    def test_task_creation_whitespace_only_title_raises_error(self):
        """Test that creating a task with whitespace-only title raises ValueError"""
        with self.assertRaises(ValueError):
            Task(1, "   ")

    def test_task_creation_none_title_raises_error(self):
        """Test that creating a task with None title raises ValueError"""
        with self.assertRaises(ValueError):
            Task(1, None)

    def test_task_str_representation(self):
        """Test string representation of a task"""
        task = Task(1, "Test Task", "Test Description", False)
        expected = "ID: 1 | Title: Test Task | Status: Incomplete | Description: Test Description"

        self.assertEqual(str(task), expected)

    def test_task_str_representation_completed(self):
        """Test string representation of a completed task"""
        task = Task(1, "Test Task", "Test Description", True)
        expected = "ID: 1 | Title: Test Task | Status: Complete | Description: Test Description"

        self.assertEqual(str(task), expected)

    def test_task_to_dict(self):
        """Test converting task to dictionary"""
        task = Task(1, "Test Task", "Test Description", True)
        expected_dict = {
            "id": 1,
            "title": "Test Task",
            "description": "Test Description",
            "completed": True
        }

        self.assertEqual(task.to_dict(), expected_dict)

    def test_task_update_success(self):
        """Test updating task title and description"""
        task = Task(1, "Original Title", "Original Description", False)
        new_title = "Updated Title"
        new_description = "Updated Description"

        task.update(title=new_title, description=new_description)

        self.assertEqual(task.title, new_title)
        self.assertEqual(task.description, new_description)
        self.assertFalse(task.completed)  # Status should remain unchanged

    def test_task_update_title_only(self):
        """Test updating only the title"""
        task = Task(1, "Original Title", "Original Description", False)
        new_title = "Updated Title"

        task.update(title=new_title)

        self.assertEqual(task.title, new_title)
        self.assertEqual(task.description, "Original Description")  # Description should remain unchanged
        self.assertFalse(task.completed)  # Status should remain unchanged

    def test_task_update_description_only(self):
        """Test updating only the description"""
        task = Task(1, "Original Title", "Original Description", False)
        new_description = "Updated Description"

        task.update(description=new_description)

        self.assertEqual(task.title, "Original Title")  # Title should remain unchanged
        self.assertEqual(task.description, new_description)
        self.assertFalse(task.completed)  # Status should remain unchanged

    def test_task_update_empty_title_raises_error(self):
        """Test that updating with empty title raises ValueError"""
        task = Task(1, "Original Title")

        with self.assertRaises(ValueError):
            task.update(title="")

    def test_task_update_whitespace_only_title_raises_error(self):
        """Test that updating with whitespace-only title raises ValueError"""
        task = Task(1, "Original Title")

        with self.assertRaises(ValueError):
            task.update(title="   ")

    def test_task_update_none_title_raises_error(self):
        """Test that updating with None title raises ValueError"""
        task = Task(1, "Original Title")

        with self.assertRaises(ValueError):
            task.update(title=None)

    def test_task_update_empty_description(self):
        """Test updating with empty description sets it to empty string"""
        task = Task(1, "Original Title", "Original Description")

        task.update(description="")

        self.assertEqual(task.description, "")

    def test_task_update_none_description(self):
        """Test updating with None description sets it to empty string"""
        task = Task(1, "Original Title", "Original Description")

        task.update(description=None)

        self.assertEqual(task.description, "")


if __name__ == '__main__':
    unittest.main()