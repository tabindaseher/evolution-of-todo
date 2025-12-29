"""
Utility functions for the Todo Console App
Contains helper functions for validation and other common operations
"""


def generate_task_id(current_max_id):
    """
    Generate the next task ID by incrementing from the current max ID

    Args:
        current_max_id (int): The current maximum ID in use

    Returns:
        int: The next available ID
    """
    return current_max_id + 1


def validate_task_id(task_id):
    """
    Validate that a task ID is a positive integer

    Args:
        task_id (any): The ID to validate

    Returns:
        bool: True if the ID is valid, False otherwise
    """
    return isinstance(task_id, int) and task_id > 0


def validate_title(title):
    """
    Validate that a title is not empty

    Args:
        title (str): The title to validate

    Returns:
        bool: True if the title is valid, False otherwise
    """
    return isinstance(title, str) and title.strip() != ""


def validate_description(description):
    """
    Validate that a description is a string (can be empty)

    Args:
        description (any): The description to validate

    Returns:
        bool: True if the description is valid, False otherwise
    """
    return isinstance(description, str)


def format_task_display(task):
    """
    Format a task for display in the console

    Args:
        task: Task object to format

    Returns:
        str: Formatted string representation of the task
    """
    status = "Complete" if task.completed else "Incomplete"
    return f"ID: {task.id} | Title: {task.title} | Status: {status} | Description: {task.description}"