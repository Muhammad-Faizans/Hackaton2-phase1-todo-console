# Data Model: Todo Advanced Features

**Feature**: Todo Advanced Features
**Date**: 2025-12-29
**Branch**: 003-todo-advanced-features

## Overview

This document defines the extended data model for the Todo application with intermediate and advanced features. The model maintains backward compatibility with the existing Basic Todo implementation while adding new fields and relationships to support the advanced functionality.

## Task Entity

### Fields

- **id** (string/UUID): Unique identifier for the task
  - Required: Yes
  - Validation: Must be unique across all tasks
  - Default: Auto-generated UUID

- **title** (string): The task title/description
  - Required: Yes
  - Validation: Non-empty string, max 500 characters
  - Default: None

- **description** (string): Detailed description of the task
  - Required: No
  - Validation: Max 2000 characters
  - Default: Empty string

- **completed** (boolean): Whether the task is completed
  - Required: Yes
  - Validation: Boolean value
  - Default: False

- **created_at** (datetime): When the task was created
  - Required: Yes
  - Validation: ISO 8601 datetime format
  - Default: Current timestamp when created

- **updated_at** (datetime): When the task was last updated
  - Required: Yes
  - Validation: ISO 8601 datetime format
  - Default: Current timestamp when updated

- **priority** (string): Priority level of the task
  - Required: No
  - Validation: One of ["high", "medium", "low"]
  - Default: "medium"
  - Note: Optional for backward compatibility with existing tasks

- **tags** (array of strings): Tags associated with the task
  - Required: No
  - Validation: Array of strings, max 10 tags per task, each tag max 50 characters
  - Default: Empty array
  - Note: Optional for backward compatibility with existing tasks

- **due_date** (datetime): Optional due date and time for the task
  - Required: No
  - Validation: ISO 8601 datetime format
  - Default: null
  - Note: Optional for backward compatibility with existing tasks

- **recurrence** (object): Recurrence rules for recurring tasks
  - Required: No
  - Validation: Object with specific recurrence properties (see below)
  - Default: null
  - Note: Optional for backward compatibility with existing tasks

- **reminder_enabled** (boolean): Whether browser notifications are enabled for this task
  - Required: No
  - Validation: Boolean value
  - Default: False
  - Note: Optional for backward compatibility with existing tasks

- **reminder_time** (datetime): Time when the reminder should trigger
  - Required: No
  - Validation: ISO 8601 datetime format, must be before due_date if both are set
  - Default: null
  - Note: Optional for backward compatibility with existing tasks

### Recurrence Object Properties

- **interval** (string): How often the task repeats
  - Required: Yes
  - Validation: One of ["daily", "weekly", "monthly"]
  - Default: None

- **end_condition** (object): When the recurrence should stop
  - Required: No
  - Validation: Object with either count or until property
  - Default: null (indefinite recurrence)

- **end_condition.count** (integer): Number of times to repeat
  - Required: No (if end_condition is specified)
  - Validation: Positive integer
  - Default: null

- **end_condition.until** (datetime): Date when recurrence should end
  - Required: No (if end_condition is specified)
  - Validation: ISO 8601 datetime format
  - Default: null

## Validation Rules

1. **Priority Validation**: If priority is set, it must be one of "high", "medium", or "low"
2. **Tags Validation**: Each tag must be a non-empty string, max 50 characters; max 10 tags per task
3. **Due Date Validation**: If set, must be a valid ISO 8601 datetime
4. **Recurrence Validation**: If recurrence is set, interval must be one of "daily", "weekly", or "monthly"
5. **Reminder Validation**: If reminder_enabled is true, reminder_time must be set and before due_date
6. **Recurrence End Validation**: If end_condition is specified, either count or until must be set (not both)

## State Transitions

### Task Completion
- When a task with recurrence is completed:
  - If recurrence has remaining occurrences (based on end_condition):
    - Create a new task with the same properties
    - Calculate next due date based on recurrence interval
  - Update the original task's completion status

### Priority Changes
- Priority can be changed at any time
- Updated_at field is updated when priority changes

### Tag Management
- Tags can be added, removed, or modified at any time
- Updated_at field is updated when tags change

## Relationships

### Task to Tags
- One task can have multiple tags (0 to 10)
- Tags are stored as an array within the task object
- Tags are normalized (case-insensitive, whitespace-trimmed)

### Task to Recurrence
- One task can have zero or one recurrence rule
- When a recurring task is completed, a new task instance is created
- The recurrence rule is preserved in the new task instance

## Migration Considerations

### From Basic Todo Model
When loading existing tasks that don't have the new fields:
1. **priority**: Set to "medium" if not present
2. **tags**: Set to empty array if not present
3. **due_date**: Set to null if not present
4. **recurrence**: Set to null if not present
5. **reminder_enabled**: Set to false if not present
6. **reminder_time**: Set to null if not present

### Data Integrity
- All new fields are optional to maintain backward compatibility
- Default values are applied during data loading for missing fields
- Existing task data is preserved without modification