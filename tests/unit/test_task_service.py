"""
Unit tests for TaskService class
Tests all core functionality of the task service
"""
import unittest
from src.models.task import Task
from src.services.task_service import TaskService


class TestTaskService(unittest.TestCase):
    def setUp(self):
        """Set up a fresh TaskService instance for each test"""
        self.service = TaskService()

    def test_add_task_success(self):
        """Test adding a task successfully"""
        title = "Test Task"
        description = "Test Description"

        task = self.service.add_task(title, description)

        # Check that the task was created with correct attributes
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, title)
        self.assertEqual(task.description, description)
        self.assertEqual(task.completed, False)

        # Check that the task was stored in the service
        self.assertEqual(len(self.service.tasks), 1)
        self.assertIn(1, self.service.tasks)
        self.assertEqual(self.service.tasks[1], task)

    def test_add_task_with_empty_description(self):
        """Test adding a task with empty description"""
        title = "Test Task"

        task = self.service.add_task(title)

        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, title)
        self.assertEqual(task.description, "")  # Should default to empty string
        self.assertEqual(task.completed, False)

    def test_add_task_empty_title_raises_error(self):
        """Test that adding a task with empty title raises ValueError"""
        with self.assertRaises(ValueError):
            self.service.add_task("")

    def test_add_task_whitespace_only_title_raises_error(self):
        """Test that adding a task with whitespace-only title raises ValueError"""
        with self.assertRaises(ValueError):
            self.service.add_task("   ")

    def test_get_task_by_id_success(self):
        """Test retrieving a task by ID successfully"""
        task = self.service.add_task("Test Task")
        retrieved_task = self.service.get_task_by_id(task.id)

        self.assertEqual(retrieved_task, task)
        self.assertEqual(retrieved_task.id, task.id)
        self.assertEqual(retrieved_task.title, task.title)

    def test_get_task_by_id_not_found(self):
        """Test retrieving a non-existent task returns None"""
        retrieved_task = self.service.get_task_by_id(999)

        self.assertIsNone(retrieved_task)

    def test_get_all_tasks_empty(self):
        """Test getting all tasks when none exist"""
        tasks = self.service.get_all_tasks()

        self.assertEqual(len(tasks), 0)
        self.assertEqual(tasks, [])

    def test_get_all_tasks_single_task(self):
        """Test getting all tasks with one task"""
        task = self.service.add_task("Test Task")
        tasks = self.service.get_all_tasks()

        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0], task)

    def test_get_all_tasks_multiple_tasks_ordered_by_id(self):
        """Test getting all tasks with multiple tasks, ordered by ID (creation order)"""
        task1 = self.service.add_task("First Task")
        task2 = self.service.add_task("Second Task")
        task3 = self.service.add_task("Third Task")

        tasks = self.service.get_all_tasks()

        self.assertEqual(len(tasks), 3)
        self.assertEqual(tasks[0].id, 1)
        self.assertEqual(tasks[1].id, 2)
        self.assertEqual(tasks[2].id, 3)
        self.assertEqual(tasks[0], task1)
        self.assertEqual(tasks[1], task2)
        self.assertEqual(tasks[2], task3)

    def test_update_task_success(self):
        """Test updating a task's title and description successfully"""
        original_task = self.service.add_task("Original Title", "Original Description")
        new_title = "Updated Title"
        new_description = "Updated Description"

        updated_task = self.service.update_task(original_task.id, new_title, new_description)

        self.assertIsNotNone(updated_task)
        self.assertEqual(updated_task.id, original_task.id)  # ID should remain the same
        self.assertEqual(updated_task.title, new_title)
        self.assertEqual(updated_task.description, new_description)
        self.assertEqual(updated_task.completed, original_task.completed)  # Status should remain unchanged

    def test_update_task_title_only(self):
        """Test updating only the title of a task"""
        original_task = self.service.add_task("Original Title", "Original Description")
        new_title = "Updated Title"

        updated_task = self.service.update_task(original_task.id, title=new_title)

        self.assertIsNotNone(updated_task)
        self.assertEqual(updated_task.title, new_title)
        self.assertEqual(updated_task.description, original_task.description)  # Description should remain unchanged

    def test_update_task_description_only(self):
        """Test updating only the description of a task"""
        original_task = self.service.add_task("Original Title", "Original Description")
        new_description = "Updated Description"

        updated_task = self.service.update_task(original_task.id, description=new_description)

        self.assertIsNotNone(updated_task)
        self.assertEqual(updated_task.description, new_description)
        self.assertEqual(updated_task.title, original_task.title)  # Title should remain unchanged

    def test_update_task_not_found(self):
        """Test updating a non-existent task returns None"""
        result = self.service.update_task(999, "New Title")

        self.assertIsNone(result)

    def test_update_task_empty_title_raises_error(self):
        """Test that updating with empty title raises ValueError"""
        task = self.service.add_task("Original Title")

        with self.assertRaises(ValueError):
            self.service.update_task(task.id, title="")

    def test_update_task_empty_title_with_whitespace_raises_error(self):
        """Test that updating with whitespace-only title raises ValueError"""
        task = self.service.add_task("Original Title")

        with self.assertRaises(ValueError):
            self.service.update_task(task.id, title="   ")

    def test_delete_task_success(self):
        """Test deleting a task successfully"""
        task = self.service.add_task("Test Task")

        result = self.service.delete_task(task.id)

        self.assertTrue(result)
        self.assertEqual(len(self.service.tasks), 0)
        self.assertNotIn(task.id, self.service.tasks)

    def test_delete_task_not_found(self):
        """Test deleting a non-existent task returns False"""
        result = self.service.delete_task(999)

        self.assertFalse(result)

    def test_toggle_task_status_complete(self):
        """Test toggling a task from incomplete to complete"""
        task = self.service.add_task("Test Task")
        self.assertFalse(task.completed)  # Initially incomplete

        toggled_task = self.service.toggle_task_status(task.id)

        self.assertIsNotNone(toggled_task)
        self.assertTrue(toggled_task.completed)

    def test_toggle_task_status_incomplete(self):
        """Test toggling a task from complete to incomplete"""
        task = self.service.add_task("Test Task")
        # First toggle to complete
        self.service.toggle_task_status(task.id)
        self.assertTrue(task.completed)

        # Now toggle back to incomplete
        toggled_task = self.service.toggle_task_status(task.id)

        self.assertIsNotNone(toggled_task)
        self.assertFalse(toggled_task.completed)

    def test_toggle_task_status_not_found(self):
        """Test toggling status of non-existent task returns None"""
        result = self.service.toggle_task_status(999)

        self.assertIsNone(result)

    def test_has_tasks_false_when_empty(self):
        """Test has_tasks returns False when no tasks exist"""
        self.assertFalse(self.service.has_tasks())

    def test_has_tasks_true_when_tasks_exist(self):
        """Test has_tasks returns True when tasks exist"""
        self.service.add_task("Test Task")

        self.assertTrue(self.service.has_tasks())


if __name__ == '__main__':
    unittest.main()