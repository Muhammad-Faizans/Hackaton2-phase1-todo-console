from datetime import datetime
from typing import Optional, List
import re


class Task:
    """
    Represents a single todo item with id, title, description, completed status, and creation timestamp.
    Extended to support priority levels, tags, due dates, recurrence, and reminders.
    """

    def __init__(self, task_id: int, title: str, description: Optional[str] = None,
                 completed: bool = False, created_at: Optional[str] = None,
                 priority: Optional[str] = "medium", tags: Optional[List[str]] = None,
                 due_date: Optional[str] = None, recurrence: Optional[dict] = None,
                 reminder_enabled: bool = False, reminder_time: Optional[str] = None):
        """
        Initialize a Task instance.

        Args:
            task_id: Unique identifier for the task
            title: Required, non-empty string representing the task
            description: Optional string with additional task details
            completed: Task completion status; defaults to False
            created_at: Timestamp of when the task was created; ISO 8601 format
            priority: Priority level of the task; one of "high", "medium", "low"; defaults to "medium"
            tags: List of tags associated with the task; defaults to empty list
            due_date: Optional due date and time for the task; ISO 8601 format
            recurrence: Recurrence rules for recurring tasks; defaults to None
            reminder_enabled: Whether browser notifications are enabled for this task; defaults to False
            reminder_time: Time when the reminder should trigger; ISO 8601 format
        """
        self.id = task_id
        self.title = title
        self.description = description
        self.completed = completed
        self.created_at = created_at or datetime.now().isoformat()
        self.updated_at = datetime.now().isoformat()
        self.priority = priority if priority in ["high", "medium", "low"] else "medium"
        self.tags = tags or []
        self.due_date = due_date
        self.recurrence = recurrence
        self.reminder_enabled = reminder_enabled
        self.reminder_time = reminder_time

    def validate(self) -> None:
        """
        Validates the task attributes according to the specification.

        Raises:
            ValueError: If validation fails
        """
        if not self.title or not self.title.strip():
            raise ValueError("Title is required and cannot be empty")

        if not isinstance(self.completed, bool):
            raise ValueError("Completed status must be a boolean value")

        if self.priority not in ["high", "medium", "low"]:
            raise ValueError("Priority must be one of 'high', 'medium', or 'low'")

        if self.tags is not None and not isinstance(self.tags, list):
            raise ValueError("Tags must be a list of strings")

        if self.tags is not None:
            for tag in self.tags:
                if not isinstance(tag, str):
                    raise ValueError("Tags must be strings")
                if len(tag) > 50:
                    raise ValueError("Each tag must be 50 characters or less")
                if len(self.tags) > 10:
                    raise ValueError("A task can have at most 10 tags")

        if self.due_date is not None:
            # Validate ISO 8601 format for due_date
            try:
                datetime.fromisoformat(self.due_date.replace('Z', '+00:00'))
            except ValueError:
                raise ValueError("Due date must be in ISO 8601 format")

        if self.reminder_time is not None and self.due_date is not None:
            if datetime.fromisoformat(self.reminder_time.replace('Z', '+00:00')) > datetime.fromisoformat(self.due_date.replace('Z', '+00:00')):
                raise ValueError("Reminder time must be before due date")

        if self.recurrence is not None:
            if not isinstance(self.recurrence, dict):
                raise ValueError("Recurrence must be a dictionary")

            if "interval" not in self.recurrence or self.recurrence["interval"] not in ["daily", "weekly", "monthly"]:
                raise ValueError("Recurrence interval must be one of 'daily', 'weekly', or 'monthly'")

            if "end_condition" in self.recurrence:
                end_condition = self.recurrence["end_condition"]
                if not isinstance(end_condition, dict):
                    raise ValueError("Recurrence end_condition must be a dictionary")

                count_present = "count" in end_condition
                until_present = "until" in end_condition

                if count_present and until_present:
                    raise ValueError("Recurrence end_condition cannot have both 'count' and 'until'")

                if count_present:
                    if not isinstance(end_condition["count"], int) or end_condition["count"] <= 0:
                        raise ValueError("Recurrence count must be a positive integer")

                if until_present:
                    try:
                        datetime.fromisoformat(end_condition["until"].replace('Z', '+00:00'))
                    except ValueError:
                        raise ValueError("Recurrence until date must be in ISO 8601 format")

    def to_dict(self) -> dict:
        """
        Convert the Task instance to a dictionary representation.

        Returns:
            Dictionary representation of the task
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
            "priority": self.priority,
            "tags": self.tags,
            "due_date": self.due_date,
            "recurrence": self.recurrence,
            "reminder_enabled": self.reminder_enabled,
            "reminder_time": self.reminder_time
        }

    @classmethod
    def from_dict(cls, data: dict):
        """
        Create a Task instance from a dictionary representation.

        Args:
            data: Dictionary containing task attributes

        Returns:
            Task instance
        """
        # Handle backward compatibility: apply defaults for missing fields
        priority = data.get("priority", "medium")
        tags = data.get("tags", [])
        due_date = data.get("due_date")
        recurrence = data.get("recurrence")
        reminder_enabled = data.get("reminder_enabled", False)
        reminder_time = data.get("reminder_time")

        # Update updated_at to current time
        task = cls(
            task_id=data["id"],
            title=data["title"],
            description=data.get("description"),
            completed=data.get("completed", False),
            created_at=data.get("created_at"),
            priority=priority,
            tags=tags,
            due_date=due_date,
            recurrence=recurrence,
            reminder_enabled=reminder_enabled,
            reminder_time=reminder_time
        )
        # Set updated_at to the value from data if available, otherwise it defaults to now in constructor
        if "updated_at" in data:
            task.updated_at = data["updated_at"]
        return task

    def update_priority(self, priority: str) -> None:
        """
        Update the priority of the task.

        Args:
            priority: New priority level; one of "high", "medium", "low"
        """
        if priority not in ["high", "medium", "low"]:
            raise ValueError("Priority must be one of 'high', 'medium', or 'low'")
        self.priority = priority
        self.updated_at = datetime.now().isoformat()

    def add_tag(self, tag: str) -> None:
        """
        Add a tag to the task after normalizing it.

        Args:
            tag: Tag to add to the task
        """
        normalized_tag = self.normalize_tag(tag)
        if normalized_tag not in self.tags:
            if len(self.tags) >= 10:
                raise ValueError("A task can have at most 10 tags")
            self.tags.append(normalized_tag)
            self.updated_at = datetime.now().isoformat()

    def remove_tag(self, tag: str) -> None:
        """
        Remove a tag from the task.

        Args:
            tag: Tag to remove from the task
        """
        normalized_tag = self.normalize_tag(tag)
        if normalized_tag in self.tags:
            self.tags.remove(normalized_tag)
            self.updated_at = datetime.now().isoformat()

    @staticmethod
    def normalize_tag(tag: str) -> str:
        """
        Normalize a tag by trimming whitespace and converting to lowercase.

        Args:
            tag: Tag to normalize

        Returns:
            Normalized tag
        """
        return tag.strip().lower()