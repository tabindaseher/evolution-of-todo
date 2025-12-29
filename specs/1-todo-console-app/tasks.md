# Implementation Tasks: Phase I – Todo Console App

**Feature**: Phase I – Todo Console App
**Branch**: 1-todo-console-app
**Generated**: 2025-12-29
**Input**: spec.md, plan.md, data-model.md, research.md, quickstart.md

## Implementation Strategy

This task list implements a Python-based console application for managing todo tasks in memory. The approach follows an MVP-first strategy, delivering core functionality incrementally with each user story being independently testable.

**MVP Scope**: User Story 1 (Add Task) - Minimum viable product includes only the ability to add tasks with unique IDs and incomplete status.

## Dependencies

User stories are prioritized in dependency order:
- US1 (Add Task) → Prerequisite for all other stories
- US2 (View Tasks) → Independent after US1
- US3 (Mark Complete) → Independent after US1
- US4 (Update Task) → Independent after US1
- US5 (Delete Task) → Independent after US1

## Parallel Execution Examples

The following tasks can be executed in parallel (marked with [P]):
- T005-T008: Task model, service, CLI, and utility implementations
- US2-US5: All user story phases can be implemented in parallel after foundational tasks

---

## Phase 1: Setup

### Goals
- Initialize project structure per implementation plan
- Set up repository with proper directory structure

### Tasks
- [x] T001 Create project structure: src/, src/models/, src/services/, src/cli/, src/lib/, tests/, tests/unit/, tests/integration/
- [x] T002 Create requirements.txt with Python 3.13+ target (no external dependencies needed)
- [x] T003 Create initial directory structure documentation

---

## Phase 2: Foundational

### Goals
- Implement core data model and service layer
- Establish in-memory storage mechanism
- Create basic CLI framework

### Tasks
- [x] T004 [P] Create Task model class in src/models/task.py with id, title, description, completed attributes
- [x] T005 [P] Create TaskService class in src/services/task_service.py with in-memory storage (dictionary)
- [x] T006 [P] Create CLI interface in src/cli/todo_app.py with menu structure
- [x] T007 [P] Create utility functions in src/lib/utils.py for ID generation and validation
- [x] T008 [P] Implement auto-incrementing ID generation starting from 1
- [x] T009 Create basic test structure in tests/unit/ and tests/integration/

---

## Phase 3: User Story 1 - Add New Task (Priority: P1)

### Goal
A user wants to add a new task to their to-do list in the console application. They provide a title and optionally a description, and the system creates the task with a unique identifier.

### Independent Test Criteria
Can be fully tested by running the console app, entering the add command, providing a title, and verifying that the task appears in the system with a unique ID and incomplete status.

### Tasks
- [x] T010 [US1] Implement add_task method in TaskService to create Task with unique ID and default incomplete status
- [x] T011 [US1] Implement CLI command for adding tasks with required title and optional description
- [x] T012 [US1] Validate that title is required and not empty
- [x] T013 [US1] Store empty description as empty string when not provided
- [x] T014 [US1] Display confirmation message: "Task added: [ID] - [Title]"
- [x] T015 [US1] Handle edge case: empty title → prompt user again
- [x] T016 [US1] Validate task is stored correctly in memory with unique ID
- [x] T017 [US1] Write unit tests for add_task functionality in tests/unit/test_task_service.py
- [x] T018 [US1] Write integration test for CLI add task in tests/integration/test_cli.py

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

### Goal
A user wants to see all their tasks at once, including their status, title, and description, displayed in an organized way in the console.

### Independent Test Criteria
Can be fully tested by adding one or more tasks and then using the view command to see all tasks displayed with their details.

### Tasks
- [x] T019 [US2] Implement get_all_tasks method in TaskService to retrieve tasks in creation order
- [x] T020 [US2] Implement CLI command for viewing tasks
- [x] T021 [US2] Display each task with ID, Title, Description, and Status ("Complete"/"Incomplete")
- [x] T022 [US2] Order tasks by creation time (ascending order)
- [x] T023 [US2] Display message "No tasks found." when no tasks exist
- [x] T024 [US2] Ensure operation is read-only (no modification)
- [x] T025 [US2] Validate display matches specification success criteria
- [x] T026 [US2] Write unit tests for get_all_tasks functionality in tests/unit/test_task_service.py
- [x] T027 [US2] Write integration test for CLI view tasks in tests/integration/test_cli.py

---

## Phase 5: User Story 3 - Mark Task Complete (Priority: P2)

### Goal
A user wants to update the status of a specific task from incomplete to complete (or vice versa) to track their progress.

### Independent Test Criteria
Can be fully tested by adding a task, marking it as complete, and then viewing it to confirm the status change.

### Tasks
- [x] T028 [US3] Implement toggle_task_status method in TaskService to switch between complete/incomplete
- [x] T029 [US3] Implement CLI command for toggling task status with task ID
- [x] T030 [US3] Validate task ID exists before toggling
- [x] T031 [US3] Display error message "Task ID not found." for non-existent IDs
- [x] T032 [US3] Display confirmation message: "Task [ID] - [Title] marked [Status]"
- [x] T033 [US3] Ensure updated status reflects in View Tasks immediately
- [x] T034 [US3] Handle edge case: multiple toggles work correctly
- [x] T035 [US3] Write unit tests for toggle_task_status functionality in tests/unit/test_task_service.py
- [x] T036 [US3] Write integration test for CLI toggle status in tests/integration/test_cli.py

---

## Phase 6: User Story 4 - Update Task Details (Priority: P3)

### Goal
A user wants to modify the title or description of an existing task without changing its ID or status.

### Independent Test Criteria
Can be fully tested by adding a task, updating its details, and then viewing it to confirm the changes.

### Tasks
- [x] T037 [US4] Implement update_task method in TaskService to modify title/description by ID
- [x] T038 [US4] Implement CLI command for updating tasks with task ID
- [x] T039 [US4] Validate task ID exists before updating
- [x] T040 [US4] Display error message "Task ID not found." for non-existent IDs
- [x] T041 [US4] Prompt user for new title and/or description
- [x] T042 [US4] Retain existing values when user provides empty input
- [x] T043 [US4] Preserve original task ID during update
- [x] T044 [US4] Display confirmation message: "Task updated: [ID] - [Title]"
- [x] T045 [US4] Validate title/description updated correctly
- [x] T046 [US4] Handle edge case: empty updates retain old data
- [x] T047 [US4] Write unit tests for update_task functionality in tests/unit/test_task_service.py
- [x] T048 [US4] Write integration test for CLI update task in tests/integration/test_cli.py

---

## Phase 7: User Story 5 - Delete Task (Priority: P3)

### Goal
A user wants to remove a task from their to-do list when it's no longer needed.

### Independent Test Criteria
Can be fully tested by adding a task, deleting it, and then viewing the task list to confirm it's no longer present.

### Tasks
- [x] T049 [US5] Implement delete_task method in TaskService to remove task by ID
- [x] T050 [US5] Implement CLI command for deleting tasks with task ID
- [x] T051 [US5] Validate task ID exists before deletion
- [x] T052 [US5] Display error message "Task ID not found." for non-existent IDs
- [x] T053 [US5] Remove task from in-memory storage
- [x] T054 [US5] Display confirmation message: "Task deleted: [ID] - [Title]"
- [x] T055 [US5] Validate task no longer exists in memory
- [x] T056 [US5] Ensure no impact on other tasks after deletion
- [x] T057 [US5] Handle edge case: deletion from empty storage
- [x] T058 [US5] Write unit tests for delete_task functionality in tests/unit/test_task_service.py
- [x] T059 [US5] Write integration test for CLI delete task in tests/integration/test_cli.py

---

## Phase 8: Polish & Cross-Cutting Concerns

### Goals
- Implement error handling and validation
- Add final touches to CLI interface
- Ensure all features work together seamlessly

### Tasks
- [x] T060 Ensure all CLI commands are clear and beginner-friendly per specification
- [x] T061 Implement graceful handling of invalid commands
- [x] T062 Add comprehensive error handling for all edge cases identified in spec
- [x] T063 Validate all features meet success criteria from specification
- [x] T064 Ensure application follows constitution requirements (in-memory only, CLI interface)
- [x] T065 Run all unit and integration tests to verify functionality
- [x] T066 Perform end-to-end testing of all 5 core operations
- [x] T067 Verify performance goals (under 2 seconds for display, under 200ms for operations)
- [x] T068 Document any remaining implementation details in README
- [x] T069 Archive spec version to specs/history/ before final implementation