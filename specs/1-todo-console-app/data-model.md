# Data Model: Phase I – Todo Console App

**Feature**: 1-todo-console-app
**Date**: 2025-12-29

## Task Entity

### Attributes
- **id**: Integer (required) - Unique identifier for the task, auto-generated
- **title**: String (required) - The task title provided by the user
- **description**: String (optional) - Optional detailed description of the task
- **completed**: Boolean (required) - Task completion status, default: false (incomplete)

### Validation Rules
- **id**: Must be unique across all tasks, auto-incrementing from 1
- **title**: Must not be empty/null, maximum length: 500 characters
- **description**: Optional field, maximum length: 1000 characters
- **completed**: Boolean value only, default value on creation: false

### State Transitions
- **Initial State**: completed = false (when task is created)
- **Transition 1**: completed = false → completed = true (when task is marked complete)
- **Transition 2**: completed = true → completed = false (when completed task is marked incomplete)

## Task List Collection

### Structure
- **Storage Type**: Dictionary (hash map) with ID as key and Task object as value
- **Access Pattern**: O(1) lookup by ID for all operations (Update, Delete, Mark Complete)
- **Ordering**: Tasks maintained in order of creation for display purposes

### Operations
- **Create**: Add new Task to collection with unique ID
- **Read All**: Retrieve all Tasks in creation order
- **Read by ID**: Retrieve specific Task by ID
- **Update**: Modify existing Task attributes (title, description) by ID
- **Delete**: Remove Task from collection by ID
- **Toggle Status**: Update completion status of Task by ID