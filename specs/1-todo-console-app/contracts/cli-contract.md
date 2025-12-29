# API Contracts: Phase I – Todo Console App

**Feature**: 1-todo-console-app
**Date**: 2025-12-29

## CLI Interface Contract

### Input Commands
The application accepts numeric input for menu selection and text input for task details.

#### Menu Commands
- `1` - Add Task
- `2` - View Tasks
- `3` - Update Task
- `4` - Delete Task
- `5` - Mark Task Complete
- `6` - Exit

#### Task Operations
- **Add Task**: Requires title (string), optional description (string)
- **Update Task**: Requires task ID (integer), optional new title (string), optional new description (string)
- **Delete Task**: Requires task ID (integer)
- **Mark Complete**: Requires task ID (integer)

### Output Format
The application outputs text to stdout in the following formats:

#### Task Display Format
```
ID: {id} | Title: {title} | Status: {completed} | Description: {description}
```

#### Confirmation Messages
- Add: `Task added with ID {id}: {title}`
- Update: `Task {id} updated: {title}`
- Delete: `Task {id} deleted`
- Mark Complete: `Task {id} marked as {status}`

#### Error Messages
- Invalid ID: `Error: Task with ID {id} not found`
- Empty Title: `Error: Title cannot be empty`
- Invalid Input: `Error: Invalid input, please try again`

### Expected Behavior
- Menu displays continuously until Exit command selected
- All operations provide immediate feedback
- Invalid inputs handled gracefully with error messages
- Data persists in memory only during session