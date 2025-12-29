"""
Task Service for the Todo Console App
Handles all business logic related to task management
"""
from src.models.task import Task


class TaskService:
    def __init__(self):
        """Initialize the task service with an empty task collection"""
        self.tasks = {}  # Dictionary with ID as key and Task object as value
        self.next_id = 1  # Auto-incrementing ID starting from 1

    def add_task(self, title, description=""):
        """
        Add a new task to the collection

        Args:
            title (str): Task title (required)
            description (str): Task description (optional)

        Returns:
            Task: The newly created task
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty")

        # Create a new task with the next available ID
        task = Task(self.next_id, title, description, completed=False)
        self.tasks[self.next_id] = task

        # Increment the next ID for the next task
        self.next_id += 1

        return task

    def get_task_by_id(self, task_id):
        """
        Retrieve a task by its ID

        Args:
            task_id (int): The ID of the task to retrieve

        Returns:
            Task: The task with the specified ID, or None if not found
        """
        return self.tasks.get(task_id)

    def get_all_tasks(self):
        """
        Retrieve all tasks in creation order

        Returns:
            list: List of all tasks ordered by creation time (ascending)
        """
        # Sort tasks by their ID to maintain creation order
        sorted_ids = sorted(self.tasks.keys())
        return [self.tasks[task_id] for task_id in sorted_ids]

    def update_task(self, task_id, title=None, description=None):
        """
        Update an existing task's title and/or description

        Args:
            task_id (int): ID of the task to update
            title (str, optional): New title
            description (str, optional): New description

        Returns:
            Task: The updated task, or None if task doesn't exist
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return None

        # If no new values are provided, retain existing values
        update_kwargs = {}
        if title is not None:
            update_kwargs['title'] = title
        if description is not None:
            update_kwargs['description'] = description

        if update_kwargs:  # Only call update if there are values to update
            task.update(**update_kwargs)

        return task

    def delete_task(self, task_id):
        """
        Delete a task by its ID

        Args:
            task_id (int): ID of the task to delete

        Returns:
            bool: True if task was deleted, False if task didn't exist
        """
        if task_id in self.tasks:
            del self.tasks[task_id]
            return True
        return False

    def toggle_task_status(self, task_id):
        """
        Toggle the completion status of a task

        Args:
            task_id (int): ID of the task to toggle

        Returns:
            Task: The updated task, or None if task doesn't exist
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return None

        # Toggle the completion status
        task.completed = not task.completed
        return task

    def has_tasks(self):
        """
        Check if there are any tasks

        Returns:
            bool: True if there are tasks, False otherwise
        """
        return len(self.tasks) > 0