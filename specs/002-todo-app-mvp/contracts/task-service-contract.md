# API Contracts: Todo Application MVP

## Task Service Interface

### createTask(title: string, description?: string) -> Task | Error
**Purpose**: Creates a new task with the provided title and optional description
**Input**:
- title: Required string, non-empty
- description: Optional string
**Output**:
- Success: Task object with all fields populated
- Error: Validation error if title is empty
**Side Effects**: New task added to the collection with unique ID and default completion status

### getTasks() -> Task[] | Error
**Purpose**: Retrieves all tasks in creation order
**Input**: None
**Output**:
- Success: Array of all Task objects in creation order (newest last)
- Error: None expected under normal conditions
**Side Effects**: None

### getTask(id: integer) -> Task | Error
**Purpose**: Retrieves a specific task by ID
**Input**: 
- id: Integer representing the task ID
**Output**:
- Success: Task object matching the ID
- Error: Task not found error if ID doesn't exist
**Side Effects**: None

### updateTask(id: integer, title?: string, description?: string) -> Task | Error
**Purpose**: Updates an existing task's title and/or description
**Input**:
- id: Integer representing the task ID to update
- title: Optional string to update the title
- description: Optional string to update the description
**Output**:
- Success: Updated Task object
- Error: Task not found error if ID doesn't exist
**Side Effects**: Modifies existing task in the collection

### toggleTaskCompletion(id: integer) -> Task | Error
**Purpose**: Toggles the completion status of a task
**Input**:
- id: Integer representing the task ID to update
**Output**:
- Success: Task object with toggled completion status
- Error: Task not found error if ID doesn't exist
**Side Effects**: Modifies completion status of existing task in the collection

### deleteTask(id: integer) -> boolean | Error
**Purpose**: Removes a task from the collection by ID
**Input**:
- id: Integer representing the task ID to delete
**Output**:
- Success: Boolean true indicating successful deletion
- Error: Task not found error if ID doesn't exist
**Side Effects**: Removes task from the collection

## Error Types

### ValidationError
**Description**: Thrown when input validation fails
**Properties**:
- message: Human-readable error message
- code: "VALIDATION_ERROR"
**Example**: "Title is required and cannot be empty"

### NotFoundError
**Description**: Thrown when a requested resource doesn't exist
**Properties**:
- message: Human-readable error message
- code: "NOT_FOUND_ERROR"
**Example**: "Task with ID 5 does not exist"

## Task Object Schema

```json
{
  "id": 1,
  "title": "string",
  "description": "string | null",
  "completed": false,
  "created_at": "ISO 8601 datetime string"
}
```