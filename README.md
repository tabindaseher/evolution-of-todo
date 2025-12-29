# Todo Console App

A simple in-memory command-line todo application built with Python.

## Features

- Add new tasks with titles and optional descriptions
- View all tasks with their status
- Update existing task titles and descriptions
- Delete tasks by ID
- Mark tasks as complete or incomplete

## Requirements

- Python 3.13+

## Installation

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt` (though this project uses only built-in Python libraries)

## Usage

Run the application:
```bash
python src/cli/todo_app.py
```

The application provides a menu-driven interface:
1. Add Task - Create a new task with a title and optional description
2. View Tasks - Display all tasks with their status
3. Update Task - Modify an existing task's title or description
4. Delete Task - Remove a task by its ID
5. Mark Task Complete/Incomplete - Toggle a task's completion status
6. Exit - Quit the application

## Architecture

The application follows a clean architecture with separation of concerns:

- `src/models/task.py` - Task model definition
- `src/services/task_service.py` - Business logic for task management
- `src/cli/todo_app.py` - Command-line interface
- `src/lib/utils.py` - Utility functions
- `tests/` - Unit and integration tests

## Testing

Run the unit tests:
```bash
python -m unittest discover tests/unit
```

Run the integration tests:
```bash
python -m unittest discover tests/integration
```

Run all tests:
```bash
python -m unittest discover tests
```

## Design Principles

- In-memory storage only (no persistence beyond application lifetime)
- Clean, readable Python code
- Beginner-friendly interface
- Deterministic behavior
- Minimalist implementation following the specification