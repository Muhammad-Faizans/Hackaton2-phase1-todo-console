# API Contracts: Todo Advanced Features

**Feature**: Todo Advanced Features
**Date**: 2025-12-29
**Branch**: 003-todo-advanced-features

## Overview

This document defines the API contracts for the intermediate and advanced features of the Todo application. The contracts specify the endpoints, request/response formats, and error handling for all new functionality while maintaining compatibility with existing Basic Todo operations.

## Task Creation with Advanced Fields

### Endpoint
`POST /api/tasks`

### Request Body
```json
{
  "title": "Task title",
  "description": "Optional task description",
  "priority": "medium",
  "tags": ["work", "urgent"],
  "due_date": "2025-12-31T10:00:00Z",
  "recurrence": {
    "interval": "weekly",
    "end_condition": {
      "count": 5
    }
  },
  "reminder_enabled": true,
  "reminder_time": "2025-12-31T09:00:00Z"
}
```

### Response (201 Created)
```json
{
  "id": "task-uuid-456",
  "title": "Task title",
  "description": "Optional task description",
  "completed": false,
  "created_at": "2025-12-29T10:00:00Z",
  "updated_at": "2025-12-29T10:00:00Z",
  "priority": "medium",
  "tags": ["work", "urgent"],
  "due_date": "2025-12-31T10:00:00Z",
  "recurrence": {
    "interval": "weekly",
    "end_condition": {
      "count": 5
    }
  },
  "reminder_enabled": true,
  "reminder_time": "2025-12-31T09:00:00Z"
}
```

### Validation
- `priority` must be one of "high", "medium", "low"
- `tags` must be an array of strings, max 10 tags, each max 50 chars
- `due_date` must be in ISO 8601 format
- `recurrence.interval` must be one of "daily", "weekly", "monthly"
- `reminder_time` must be before `due_date` if both are set

## Task Update with Advanced Fields

### Endpoint
`PUT /api/tasks/{id}`

### Request Body
```json
{
  "title": "Updated task title",
  "description": "Updated task description",
  "priority": "high",
  "tags": ["work", "home", "urgent"],
  "due_date": "2025-12-31T10:00:00Z",
  "recurrence": {
    "interval": "daily",
    "end_condition": {
      "until": "2026-01-31T10:00:00Z"
    }
  },
  "reminder_enabled": false,
  "reminder_time": null
}
```

### Response (200 OK)
```json
{
  "id": "task-uuid-456",
  "title": "Updated task title",
  "description": "Updated task description",
  "completed": false,
  "created_at": "2025-12-29T10:00:00Z",
  "updated_at": "2025-12-29T11:00:00Z",
  "priority": "high",
  "tags": ["work", "home", "urgent"],
  "due_date": "2025-12-31T10:00:00Z",
  "recurrence": {
    "interval": "daily",
    "end_condition": {
      "until": "2026-01-31T10:00:00Z"
    }
  },
  "reminder_enabled": false,
  "reminder_time": null
}
```

## Task Search

### Endpoint
`GET /api/tasks/search?q={keyword}`

### Query Parameters
- `q` (required): Search keyword to match in title and description

### Response (200 OK)
```json
{
  "query": "meeting",
  "results": [
    {
      "id": "task-uuid-123",
      "title": "Team meeting",
      "description": "Weekly team sync",
      "completed": false,
      "created_at": "2025-12-28T10:00:00Z",
      "updated_at": "2025-12-28T10:00:00Z",
      "priority": "medium",
      "tags": ["work"],
      "due_date": "2025-12-29T09:00:00Z",
      "recurrence": null,
      "reminder_enabled": false,
      "reminder_time": null
    }
  ],
  "total": 1,
  "took_ms": 15
}
```

## Task Filtering

### Endpoint
`GET /api/tasks?filter={filter_params}`

### Query Parameters
- `completed`: boolean (true/false) - filter by completion status
- `priority`: string - filter by priority level (high, medium, low)
- `tag`: string - filter by tag (can be used multiple times)
- `has_due_date`: boolean (true/false) - filter by presence of due date

### Example Request
`GET /api/tasks?completed=false&priority=high&tag=work&has_due_date=true`

### Response (200 OK)
```json
{
  "filters": {
    "completed": false,
    "priority": "high",
    "tag": ["work"],
    "has_due_date": true
  },
  "results": [
    {
      "id": "task-uuid-456",
      "title": "Important work task",
      "description": "Critical work item",
      "completed": false,
      "created_at": "2025-12-29T09:00:00Z",
      "updated_at": "2025-12-29T09:00:00Z",
      "priority": "high",
      "tags": ["work", "urgent"],
      "due_date": "2025-12-30T17:00:00Z",
      "recurrence": null,
      "reminder_enabled": true,
      "reminder_time": "2025-12-30T16:00:00Z"
    }
  ],
  "total": 1
}
```

## Task Sorting

### Endpoint
`GET /api/tasks?sort={field}&order={asc|desc}`

### Query Parameters
- `sort`: field to sort by (due_date, priority, title)
- `order`: sort order (asc, desc) - defaults to asc

### Example Request
`GET /api/tasks?sort=priority&order=desc`

### Response (200 OK)
```json
{
  "sort": {
    "field": "priority",
    "order": "desc"
  },
  "results": [
    {
      "id": "task-uuid-789",
      "title": "High priority task",
      "description": "This is urgent",
      "completed": false,
      "created_at": "2025-12-29T08:00:00Z",
      "updated_at": "2025-12-29T08:00:00Z",
      "priority": "high",
      "tags": ["urgent"],
      "due_date": "2025-12-30T10:00:00Z",
      "recurrence": null,
      "reminder_enabled": false,
      "reminder_time": null
    },
    {
      "id": "task-uuid-123",
      "title": "Medium priority task",
      "description": "Regular task",
      "completed": false,
      "created_at": "2025-12-29T09:00:00Z",
      "updated_at": "2025-12-29T09:00:00Z",
      "priority": "medium",
      "tags": [],
      "due_date": null,
      "recurrence": null,
      "reminder_enabled": false,
      "reminder_time": null
    }
  ],
  "total": 2
}
```

## Task Completion with Recurrence Handling

### Endpoint
`POST /api/tasks/{id}/complete`

### Request Body
```json
{
  "completed": true
}
```

### Response (200 OK)
```json
{
  "id": "task-uuid-456",
  "title": "Recurring task",
  "description": "This repeats weekly",
  "completed": true,
  "created_at": "2025-12-28T10:00:00Z",
  "updated_at": "2025-12-29T10:00:00Z",
  "priority": "medium",
  "tags": ["recurring"],
  "due_date": "2025-12-29T10:00:00Z",
  "recurrence": {
    "interval": "weekly",
    "end_condition": {
      "count": 3
    }
  },
  "reminder_enabled": false,
  "reminder_time": null,
  "next_instance": {
    "id": "task-uuid-457",
    "title": "Recurring task",
    "due_date": "2026-01-05T10:00:00Z"
  }
}
```

### Special Handling
- If the task has recurrence rules, a new instance is created after completion
- The new instance has updated due dates based on the recurrence interval
- If the recurrence end condition is met, no new instance is created

## Error Responses

### Validation Error (400 Bad Request)
```json
{
  "error": "validation_error",
  "message": "Invalid input data",
  "details": [
    {
      "field": "priority",
      "message": "Priority must be one of 'high', 'medium', 'low'"
    }
  ]
}
```

### Not Found (404 Not Found)
```json
{
  "error": "not_found",
  "message": "Task with id 'task-uuid-123' does not exist"
}
```

### Server Error (500 Internal Server Error)
```json
{
  "error": "server_error",
  "message": "An unexpected error occurred"
}
```