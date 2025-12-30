"""
Recurrence service for handling recurring task logic.
"""
from typing import Dict, Any, Optional
from datetime import datetime, timedelta
from src.models.task import Task


class RecurrenceService:
    """
    Service class for handling recurring task operations.
    """
    
    def __init__(self):
        """
        Initialize the RecurrenceService.
        """
        pass
    
    def calculate_next_occurrence(self, task: Task) -> Optional[str]:
        """
        Calculate the next occurrence date for a recurring task.
        
        Args:
            task: Task instance with recurrence information
            
        Returns:
            ISO format string of next occurrence date or None if no recurrence
        """
        if not task.recurrence:
            return None
        
        recurrence = task.recurrence
        interval = recurrence.get('interval')
        
        # Use the task's updated_at or created_at as the reference date
        reference_date_str = task.updated_at or task.created_at
        if not reference_date_str:
            return None
        
        try:
            reference_date = datetime.fromisoformat(reference_date_str.replace('Z', '+00:00'))
        except ValueError:
            return None
        
        if interval == 'daily':
            next_date = reference_date + timedelta(days=1)
        elif interval == 'weekly':
            next_date = reference_date + timedelta(weeks=1)
        elif interval == 'monthly':
            # For monthly, we'll add approximately 1 month (30 days)
            # In a full implementation, we'd handle month boundaries properly
            next_date = reference_date + timedelta(days=30)
        else:
            return None
        
        return next_date.isoformat()
    
    def is_recurrence_complete(self, task: Task) -> bool:
        """
        Check if a recurring task has completed all its occurrences.
        
        Args:
            task: Task instance with recurrence information
            
        Returns:
            True if recurrence is complete, False otherwise
        """
        if not task.recurrence:
            return False
        
        recurrence = task.recurrence
        end_condition = recurrence.get('end_condition', {})
        
        # If no end condition, recurrence is indefinite
        if not end_condition:
            return False
        
        # Check if count limit reached
        if 'count' in end_condition:
            # In a full implementation, we'd track how many instances have been created
            # For now, we'll return False to indicate recurrence is not complete
            return False
        
        # Check if until date reached
        if 'until' in end_condition:
            until_date = end_condition['until']
            current_date = datetime.now()
            try:
                until_dt = datetime.fromisoformat(until_date.replace('Z', '+00:00'))
                return current_date >= until_dt
            except ValueError:
                return False
        
        return False
    
    def create_next_instance(self, task: Task) -> Optional[Task]:
        """
        Create the next instance of a recurring task.
        
        Args:
            task: The completed recurring task
            
        Returns:
            New Task instance for the next occurrence, or None if recurrence is complete
        """
        if not task.recurrence:
            return None
        
        # Check if recurrence is complete
        if self.is_recurrence_complete(task):
            return None
        
        # Calculate next occurrence date
        next_due_date = self.calculate_next_occurrence(task)
        if not next_due_date:
            return None
        
        # Create a new task with the same properties but updated due date
        from src.services.task_service import TaskService  # Import here to avoid circular dependency
        task_service = TaskService()
        max_id = max([t.id for t in task_service.get_all_tasks()], default=0)
        new_task_id = max_id + 1
        
        new_task = Task(
            task_id=new_task_id,
            title=task.title,
            description=task.description,
            priority=task.priority,
            tags=task.tags,
            due_date=next_due_date,
            recurrence=task.recurrence,
            reminder_enabled=task.reminder_enabled,
            reminder_time=task.reminder_time
        )
        
        return new_task