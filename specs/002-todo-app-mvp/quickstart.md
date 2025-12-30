# Quickstart Guide: Todo Application MVP

## Getting Started

### Prerequisites
- Python 3.11 or higher
- No additional dependencies required

### Setup
1. Clone or download the repository
2. Navigate to the project directory
3. Ensure Python 3.11+ is installed and accessible from command line

### Running the Application
```bash
cd src/cli
python todo_app.py
```

## Basic Usage

### Adding a Task
```
add "Buy groceries" "Milk, bread, eggs"
```
- Creates a new task with title "Buy groceries" and description "Milk, bread, eggs"
- Task will have a unique ID and default completion status of false

### Viewing All Tasks
```
list
```
- Displays all tasks in creation order (newest last)
- Shows ID, title, and completion status for each task

### Updating a Task
```
update 1 "Buy groceries and cook dinner" "Milk, bread, eggs, chicken"
```
- Updates the task with ID 1 with the new title and description
- Other fields remain unchanged

### Marking a Task as Complete
```
complete 1
```
- Toggles the completion status of task with ID 1
- If incomplete, marks as complete; if complete, marks as incomplete

### Deleting a Task
```
delete 1
```
- Removes the task with ID 1 from the system
- Cannot be undone

## Error Handling

### Common Errors
- `ValidationError`: Occurs when required fields are missing (e.g., empty title)
- `NotFoundError`: Occurs when trying to update/delete a non-existent task

### Example Error Response
```
Error: Task with ID 5 does not exist
Code: NOT_FOUND_ERROR
```

## Data Persistence
- Tasks are automatically saved to `tasks.json` in the application directory
- Data persists between application runs
- Maximum of 1,000 tasks supported

## Testing
To run the unit tests:
```bash
cd tests/unit
python -m unittest discover
```