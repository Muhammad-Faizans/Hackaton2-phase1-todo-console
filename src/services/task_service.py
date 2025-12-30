"""
Task service for handling business logic related to tasks.
"""
from typing import List, Dict, Any, Optional
from src.models.task import Task
from src.lib import utils
import json
import os
from datetime import datetime
import logging
from src.services.notification_service import NotificationService


class TaskService:
    """
    Service class for handling task-related operations including
    creation, retrieval, updating, deletion, and advanced features
    like search, filter, sort, recurrence, and notifications.
    """
    
    def __init__(self, storage_file: str = "tasks.json"):
        """
        Initialize the TaskService with a storage file.

        Args:
            storage_file: Path to the JSON file for task storage
        """
        self.storage_file = storage_file
        self.tasks: List[Task] = []

        # Set up logging
        self.logger = logging.getLogger(__name__)
        self.logger.setLevel(logging.INFO)

        # Create console handler if not exists
        if not self.logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)

        # Initialize notification service
        self.notification_service = NotificationService()

        self.load_tasks()
    
    def load_tasks(self) -> None:
        """
        Load tasks from the storage file.
        """
        if os.path.exists(self.storage_file):
            try:
                with open(self.storage_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.tasks = [Task.from_dict(task_data) for task_data in data]
            except (json.JSONDecodeError, KeyError):
                # If there's an error loading the file, start with an empty list
                self.tasks = []
        else:
            # If the file doesn't exist, start with an empty list
            self.tasks = []
    
    def save_tasks(self) -> None:
        """
        Save tasks to the storage file.
        """
        with open(self.storage_file, 'w', encoding='utf-8') as f:
            json.dump([task.to_dict() for task in self.tasks], f, indent=2)
    
    def create_task(self, title: str, description: Optional[str] = None,
                   priority: Optional[str] = "medium", tags: Optional[List[str]] = None,
                   due_date: Optional[str] = None, recurrence: Optional[dict] = None,
                   reminder_enabled: bool = False, reminder_time: Optional[str] = None) -> Task:
        """
        Create a new task with the provided details.
        
        Args:
            title: Task title
            description: Task description
            priority: Task priority ("high", "medium", "low")
            tags: List of tags for the task
            due_date: Due date for the task
            recurrence: Recurrence rules for the task
            reminder_enabled: Whether to enable reminders
            reminder_time: Time for the reminder
            
        Returns:
            Created Task instance
        """
        # Normalize tags
        if tags:
            tags = [utils.normalize_tag(tag) for tag in tags]
        
        # Generate a new ID (using max ID + 1)
        new_id = max([task.id for task in self.tasks], default=0) + 1
        
        task = Task(
            task_id=new_id,
            title=title,
            description=description,
            priority=priority,
            tags=tags,
            due_date=due_date,
            recurrence=recurrence,
            reminder_enabled=reminder_enabled,
            reminder_time=reminder_time
        )
        
        # Validate the task before adding
        task.validate()
        
        self.tasks.append(task)
        self.save_tasks()
        
        return task
    
    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.
        
        Args:
            task_id: ID of the task to retrieve
            
        Returns:
            Task instance if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks.
        
        Returns:
            List of all Task instances
        """
        return self.tasks.copy()
    
    def update_task(self, task_id: int, **kwargs) -> Optional[Task]:
        """
        Update a task with the provided fields.
        
        Args:
            task_id: ID of the task to update
            **kwargs: Fields to update (title, description, completed, priority, etc.)
            
        Returns:
            Updated Task instance if found, None otherwise
        """
        task = self.get_task(task_id)
        if not task:
            return None
        
        # Update fields based on provided kwargs
        for field, value in kwargs.items():
            if hasattr(task, field):
                # Special handling for tags to normalize them
                if field == 'tags' and value:
                    value = [utils.normalize_tag(tag) for tag in value]
                
                setattr(task, field, value)
        
        # Validate the updated task
        task.validate()
        
        # Update the updated_at timestamp
        task.updated_at = datetime.now().isoformat()
        
        self.save_tasks()
        return task
    
    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.
        
        Args:
            task_id: ID of the task to delete
            
        Returns:
            True if task was deleted, False if not found
        """
        task = self.get_task(task_id)
        if not task:
            return False
        
        self.tasks.remove(task)
        self.save_tasks()
        return True
    
    def complete_task(self, task_id: int) -> Optional[Task]:
        """
        Mark a task as completed.

        Args:
            task_id: ID of the task to complete

        Returns:
            Completed Task instance if found, None otherwise
        """
        task = self.get_task(task_id)
        if not task:
            return None

        # Mark as completed
        task.completed = True
        task.updated_at = datetime.now().isoformat()

        # Handle recurrence - create a new instance if needed
        if task.recurrence:
            if not utils.is_recurrence_complete(task.to_dict()):
                next_occurrence = utils.calculate_next_occurrence(task.to_dict())
                if next_occurrence:
                    # Create a new task instance with updated due date
                    new_task = Task(
                        task_id=max([t.id for t in self.tasks], default=0) + 1,
                        title=task.title,
                        description=task.description,
                        priority=task.priority,
                        tags=task.tags,
                        due_date=next_occurrence,
                        recurrence=task.recurrence,
                        reminder_enabled=task.reminder_enabled,
                        reminder_time=task.reminder_time
                    )
                    self.tasks.append(new_task)
                    # Schedule notification for the new task if needed
                    if new_task.reminder_enabled and new_task.reminder_time:
                        self.notification_service.schedule_reminder(new_task)

        self.save_tasks()
        return task

    def toggle_task_completion(self, task_id: int) -> Optional[Task]:
        """
        Toggle the completion status of a task.

        Args:
            task_id: ID of the task to toggle

        Returns:
            Updated Task instance if found, None otherwise
        """
        task = self.get_task(task_id)
        if not task:
            return None

        # Toggle completion status
        task.completed = not task.completed
        task.updated_at = datetime.now().isoformat()

        # Handle recurrence - create a new instance if task is being marked as complete
        # and the task has recurrence rules
        if task.completed and task.recurrence:
            if not utils.is_recurrence_complete(task.to_dict()):
                next_occurrence = utils.calculate_next_occurrence(task.to_dict())
                if next_occurrence:
                    # Create a new task instance with updated due date
                    new_task = Task(
                        task_id=max([t.id for t in self.tasks], default=0) + 1,
                        title=task.title,
                        description=task.description,
                        priority=task.priority,
                        tags=task.tags,
                        due_date=next_occurrence,
                        recurrence=task.recurrence,
                        reminder_enabled=task.reminder_enabled,
                        reminder_time=task.reminder_time
                    )
                    self.tasks.append(new_task)
                    # Schedule notification for the new task if needed
                    if new_task.reminder_enabled and new_task.reminder_time:
                        self.notification_service.schedule_reminder(new_task)

        self.save_tasks()
        return task
    
    def search_tasks(self, query: str) -> List[Task]:
        """
        Search tasks by keyword in title and description.
        
        Args:
            query: Search query string
            
        Returns:
            List of matching Task instances
        """
        task_dicts = [task.to_dict() for task in self.tasks]
        matching_dicts = utils.search_tasks(task_dicts, query)
        return [Task.from_dict(task_dict) for task_dict in matching_dicts]
    
    def filter_tasks(self, completed: Optional[bool] = None,
                    priority: Optional[str] = None,
                    tags: Optional[List[str]] = None,
                    has_due_date: Optional[bool] = None) -> List[Task]:
        """
        Filter tasks by various criteria.
        
        Args:
            completed: Filter by completion status
            priority: Filter by priority level
            tags: Filter by tags (tasks must have all specified tags)
            has_due_date: Filter by presence of due date
            
        Returns:
            List of filtered Task instances
        """
        task_dicts = [task.to_dict() for task in self.tasks]
        filtered_dicts = utils.filter_tasks(
            task_dicts,
            completed=completed,
            priority=priority,
            tags=tags,
            has_due_date=has_due_date
        )
        return [Task.from_dict(task_dict) for task_dict in filtered_dicts]
    
    def sort_tasks(self, sort_field: str = 'title', sort_order: str = 'asc') -> List[Task]:
        """
        Sort tasks by specified field.
        
        Args:
            sort_field: Field to sort by ('title', 'priority', 'due_date')
            sort_order: Sort order ('asc' or 'desc')
            
        Returns:
            List of sorted Task instances
        """
        task_dicts = [task.to_dict() for task in self.tasks]
        sorted_dicts = utils.sort_tasks(task_dicts, sort_field, sort_order)
        return [Task.from_dict(task_dict) for task_dict in sorted_dicts]
    
    def update_task_priority(self, task_id: int, priority: str) -> Optional[Task]:
        """
        Update the priority of a task.

        Args:
            task_id: ID of the task to update
            priority: New priority level ("high", "medium", "low")

        Returns:
            Updated Task instance if found, None otherwise
        """
        task = self.get_task(task_id)
        if not task:
            self.logger.warning(f"Attempted to update priority for non-existent task ID: {task_id}")
            return None

        old_priority = task.priority
        task.update_priority(priority)
        self.save_tasks()
        self.logger.info(f"Task {task_id} priority updated from '{old_priority}' to '{priority}'")
        return task
    
    def add_task_tag(self, task_id: int, tag: str) -> Optional[Task]:
        """
        Add a tag to a task.

        Args:
            task_id: ID of the task to update
            tag: Tag to add to the task

        Returns:
            Updated Task instance if found, None otherwise
        """
        task = self.get_task(task_id)
        if not task:
            self.logger.warning(f"Attempted to add tag to non-existent task ID: {task_id}")
            return None

        old_tag_count = len(task.tags)
        task.add_tag(tag)
        self.save_tasks()
        self.logger.info(f"Tag '{tag}' added to task {task_id}. Tag count: {old_tag_count} -> {len(task.tags)}")
        return task

    def remove_task_tag(self, task_id: int, tag: str) -> Optional[Task]:
        """
        Remove a tag from a task.

        Args:
            task_id: ID of the task to update
            tag: Tag to remove from the task

        Returns:
            Updated Task instance if found, None otherwise
        """
        task = self.get_task(task_id)
        if not task:
            self.logger.warning(f"Attempted to remove tag from non-existent task ID: {task_id}")
            return None

        old_tag_count = len(task.tags)
        task.remove_tag(tag)
        self.save_tasks()
        self.logger.info(f"Tag '{tag}' removed from task {task_id}. Tag count: {old_tag_count} -> {len(task.tags)}")
        return task

    def update_task_reminder(self, task_id: int, reminder_enabled: bool, reminder_time: Optional[str] = None) -> Optional[Task]:
        """
        Update the reminder settings for a task.

        Args:
            task_id: ID of the task to update
            reminder_enabled: Whether to enable reminders for this task
            reminder_time: Time for the reminder (ISO format)

        Returns:
            Updated Task instance if found, None otherwise
        """
        task = self.get_task(task_id)
        if not task:
            self.logger.warning(f"Attempted to update reminder for non-existent task ID: {task_id}")
            return None

        old_reminder_enabled = task.reminder_enabled
        old_reminder_time = task.reminder_time

        task.reminder_enabled = reminder_enabled
        if reminder_time is not None:
            task.reminder_time = reminder_time

        # If enabling reminder, schedule it
        if reminder_enabled and reminder_time:
            self.notification_service.schedule_reminder(task)
        # If disabling reminder, cancel it
        elif not reminder_enabled and old_reminder_enabled:
            self.notification_service.cancel_reminder(task_id)

        self.save_tasks()
        self.logger.info(f"Reminder settings updated for task {task_id}: "
                        f"enabled={reminder_enabled}, time={reminder_time}")
        return task