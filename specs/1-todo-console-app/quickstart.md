# Quickstart Guide: Phase I – Todo Console App

**Feature**: 1-todo-console-app
**Date**: 2025-12-29

## Getting Started

The Todo Console App is a Python-based command-line application for managing tasks in memory. The application provides the following functionality:

1. Add new tasks with titles and optional descriptions
2. View all tasks with their status
3. Update existing task titles and descriptions
4. Delete tasks by ID
5. Mark tasks as complete or incomplete

## Running the Application

The application will be run using Python 3.13+:

```bash
python src/cli/todo_app.py
```

## Using the Application

Once the application is running, you will see a menu with the following options:

1. **Add Task**: Creates a new task with a unique ID and "incomplete" status
   - Enter a title (required)
   - Optionally enter a description
   - The system assigns a unique ID and confirms creation

2. **View Tasks**: Displays all tasks with ID, title, description, and completion status
   - Tasks are shown in order of creation
   - Shows completion status clearly

3. **Update Task**: Modify an existing task's title and/or description
   - Enter the task ID to update
   - Enter new title (or press Enter to keep current)
   - Enter new description (or press Enter to keep current)

4. **Delete Task**: Remove a task from the list
   - Enter the task ID to delete
   - Confirmation message shown after deletion

5. **Mark Task Complete**: Toggle a task's completion status
   - Enter the task ID
   - System toggles between "complete" and "incomplete"
   - Confirmation message shows new status

6. **Exit**: Quit the application

## Error Handling

The application handles invalid inputs gracefully:

- Non-existent task IDs will show an error message
- Empty titles will prompt for re-entry
- Invalid menu selections will prompt for valid selection

## Example Workflow

1. Start the application
2. Add a task: "Buy groceries" with optional description
3. View all tasks to see your new task
4. Mark the task as complete
5. View tasks again to see the status change
6. Add more tasks and experiment with all features