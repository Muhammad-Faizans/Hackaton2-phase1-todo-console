# Data Model: Todo Application MVP

## Task Entity

### Attributes
- **id** (integer): Unique identifier for the task; auto-incremented
- **title** (string): Required, non-empty string representing the task
- **description** (string): Optional string with additional task details
- **completed** (boolean): Task completion status; defaults to false
- **created_at** (datetime): Timestamp of when the task was created; ISO 8601 format

### Validation Rules
- `title` must be a non-empty string (length > 0)
- `id` must be unique within the system
- `completed` must be a boolean value
- `created_at` must be a valid ISO 8601 datetime string

### State Transitions
- New task: `completed` defaults to `false`
- Task completion: `completed` changes from `false` to `true`
- Task reversion: `completed` changes from `true` to `false`

## Task Collection

### Structure
- A list/array of Task entities
- Maintains order of creation (newest last)
- Maximum capacity: 1,000 tasks

### Operations
- Add: Append new task to the end of the collection
- Read: Retrieve tasks maintaining creation order
- Update: Modify specific task by ID
- Delete: Remove specific task by ID
- Query: Filter tasks by completion status

## Persistence Model

### Storage Format
- JSON file containing an array of Task objects
- File name: `tasks.json`
- Location: Application directory

### Schema
```json
[
  {
    "id": 1,
    "title": "string",
    "description": "string | null",
    "completed": false,
    "created_at": "ISO 8601 datetime string"
  },
  {
    "id": 2,
    "title": "string",
    "description": "string | null",
    "completed": true,
    "created_at": "ISO 8601 datetime string"
  }
]
```

### Constraints
- File must be valid JSON
- Maximum 1,000 tasks in the array
- All required fields must be present for each task
- IDs must be unique and sequential