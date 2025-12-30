# Quickstart Guide: Todo Advanced Features

**Feature**: Todo Advanced Features
**Date**: 2025-12-29
**Branch**: 003-todo-advanced-features

## Overview

This guide provides a quick introduction to the new intermediate and advanced features of the Todo application. It covers how to use the new functionality and how it integrates with existing basic todo operations.

## Prerequisites

- Python 3.11 or higher
- All dependencies from requirements.txt installed
- Basic Todo application already working

## Setup

1. Clone or update to the `003-todo-advanced-features` branch
2. Install dependencies: `pip install -r requirements.txt`
3. Run the application: `python -m src.cli.main`

## New Features Overview

### 1. Task Priorities

Set and manage task priorities to focus on important items:

```bash
# Create a task with high priority
todo add "Important meeting" --priority high

# Update a task's priority
todo update 123 --priority low

# View tasks sorted by priority
todo list --sort priority
```

Priority levels:
- `high`: Most urgent tasks
- `medium`: Default priority for new tasks
- `low`: Less urgent tasks

### 2. Task Tags

Organize tasks with multiple tags:

```bash
# Create a task with tags
todo add "Prepare presentation" --tags work,meeting

# Filter tasks by tag
todo list --tag work

# Add tags to existing task
todo update 123 --tags work,important,meeting
```

### 3. Search Functionality

Find tasks quickly by keyword:

```bash
# Search for tasks containing "meeting"
todo search meeting

# Search is real-time and matches title and description
todo search "project update"
```

### 4. Advanced Filtering

Filter tasks by multiple criteria:

```bash
# Filter by completion status
todo list --completed false

# Filter by priority
todo list --priority high

# Combine filters
todo list --completed false --priority high --tag work
```

### 5. Sorting Options

Sort tasks in different ways:

```bash
# Sort by due date
todo list --sort due_date

# Sort by priority
todo list --sort priority

# Sort alphabetically
todo list --sort title
```

### 6. Due Dates

Set optional due dates for tasks:

```bash
# Create a task with a due date
todo add "Submit report" --due-date "2025-12-31 17:00"

# Update due date
todo update 123 --due-date "2025-12-30 10:00"

# List tasks with due dates
todo list --has-due-date true
```

### 7. Recurring Tasks

Create tasks that repeat automatically:

```bash
# Create a daily recurring task
todo add "Daily standup" --recurrence daily

# Create a weekly recurring task with end condition
todo add "Weekly review" --recurrence weekly --recurrence-end after:5

# Create a monthly recurring task
todo add "Monthly budget" --recurrence monthly
```

When a recurring task is completed, a new instance is automatically created based on the recurrence rules.

### 8. Browser Notifications

Enable reminders for tasks:

```bash
# Enable reminder for a task (requires browser permission)
todo update 123 --reminder-enabled true --reminder-time "2025-12-31 16:00"

# Disable reminder
todo update 123 --reminder-enabled false
```

## Migration from Basic Todo

All existing tasks remain fully functional with the new features:

- Existing tasks automatically get "medium" priority
- Existing tasks have empty tags array
- Existing tasks have no due dates or recurrence rules
- All existing CLI commands continue to work as before

## Performance Considerations

- Search, filter, and sort operations are optimized for up to 2,000 tasks
- For better performance with large task lists, use specific filters to reduce the dataset
- Recurring tasks are processed efficiently to avoid performance degradation

## Troubleshooting

### Browser Notifications Not Working
1. Check that you've granted notification permissions to the application
2. Verify that your browser supports the Notification API
3. Ensure the reminder time is set correctly

### Search Not Finding Expected Results
1. Search matches both title and description fields
2. Search is case-insensitive
3. Use more specific keywords if getting too many results

### Recurring Tasks Not Generating
1. Verify the recurrence rules are set correctly
2. Check that the task was properly marked as completed
3. Ensure the end condition hasn't been reached

## Next Steps

1. Try creating a few tasks with priorities and tags
2. Experiment with different search and filter combinations
3. Set up a recurring task to see how it works
4. Enable reminders for time-sensitive tasks