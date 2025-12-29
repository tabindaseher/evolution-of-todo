"""
Task model for the Todo Console App
Represents a single todo task with ID, title, description, and completion status
"""

class Task:
    def __init__(self, task_id, title, description="", completed=False):
        """
        Initialize a Task instance

        Args:
            task_id (int): Unique identifier for the task
            title (str): Task title (required)
            description (str): Task description (optional, defaults to empty string)
            completed (bool): Completion status (defaults to False)
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty")

        self.id = task_id
        self.title = title.strip()
        self.description = description if description is not None else ""
        self.completed = completed

    def __str__(self):
        """String representation of the task"""
        status = "Complete" if self.completed else "Incomplete"
        return f"ID: {self.id} | Title: {self.title} | Status: {status} | Description: {self.description}"

    def to_dict(self):
        """Convert task to dictionary representation"""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed
        }

    def update(self, **kwargs):
        """
        Update task title and/or description

        Args:
            title (str, optional): New title
            description (str, optional): New description
        """
        if 'title' in kwargs:
            title = kwargs['title']
            if title is None or (isinstance(title, str) and (not title or not title.strip())):
                raise ValueError("Title cannot be empty")
            self.title = title.strip()

        if 'description' in kwargs:
            description = kwargs['description']
            # If description is explicitly provided (even if None), set it to empty string
            self.description = description if description is not None else ""