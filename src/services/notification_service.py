"""
Notification service for handling browser-based time reminders.
"""
from typing import Optional
import threading
import time
from datetime import datetime
from src.models.task import Task


class NotificationService:
    """
    Service class for handling browser-based time reminders for tasks.
    """
    
    def __init__(self):
        """
        Initialize the NotificationService.
        """
        self.active_reminders = {}
        self._stop_flag = False
    
    def schedule_reminder(self, task: Task) -> bool:
        """
        Schedule a browser notification for a task.
        
        Args:
            task: Task instance with reminder information
            
        Returns:
            True if reminder was scheduled successfully, False otherwise
        """
        if not task.reminder_enabled or not task.reminder_time:
            return False
        
        try:
            reminder_time = datetime.fromisoformat(task.reminder_time.replace('Z', '+00:00'))
            current_time = datetime.now()
            
            # Calculate delay in seconds
            delay = (reminder_time - current_time).total_seconds()
            
            if delay <= 0:
                # Reminder time has already passed
                self._trigger_notification(task)
                return True
            
            # Schedule the reminder in a separate thread
            reminder_thread = threading.Thread(
                target=self._wait_and_trigger,
                args=(task, delay),
                daemon=True
            )
            reminder_thread.start()
            
            # Store the thread reference
            self.active_reminders[task.id] = reminder_thread
            
            return True
        except Exception as e:
            print(f"Error scheduling reminder for task {task.id}: {e}")
            return False
    
    def _wait_and_trigger(self, task: Task, delay: float) -> None:
        """
        Internal method to wait for the reminder time and trigger notification.
        
        Args:
            task: Task instance to remind about
            delay: Delay in seconds before triggering the notification
        """
        try:
            # Wait for the specified delay or until stop flag is set
            start_time = time.time()
            while time.time() - start_time < delay and not self._stop_flag:
                time.sleep(0.1)  # Check every 100ms
            
            if not self._stop_flag:
                self._trigger_notification(task)
        except Exception as e:
            print(f"Error in reminder thread for task {task.id}: {e}")
    
    def _trigger_notification(self, task: Task) -> None:
        """
        Internal method to trigger the browser notification.
        
        Args:
            task: Task instance to remind about
        """
        try:
            # In a real implementation, this would use browser notifications
            # For now, we'll just print to console
            print(f"\n🔔 REMINDER: Task '{task.title}' is due soon!")
            print(f"   Description: {task.description or 'No description'}")
            print(f"   Due: {task.due_date}")
            
            # Remove from active reminders
            if task.id in self.active_reminders:
                del self.active_reminders[task.id]
        except Exception as e:
            print(f"Error triggering notification for task {task.id}: {e}")
    
    def cancel_reminder(self, task_id: int) -> bool:
        """
        Cancel a scheduled reminder for a task.
        
        Args:
            task_id: ID of the task whose reminder should be canceled
            
        Returns:
            True if reminder was canceled, False if not found
        """
        if task_id in self.active_reminders:
            # In a real implementation, we would need to interrupt the thread
            # For now, we'll just remove it from our tracking
            del self.active_reminders[task_id]
            return True
        return False
    
    def get_active_reminders_count(self) -> int:
        """
        Get the count of active reminders.
        
        Returns:
            Number of active reminders
        """
        return len(self.active_reminders)
    
    def stop_all_reminders(self) -> None:
        """
        Stop all active reminders.
        """
        self._stop_flag = True
        self.active_reminders.clear()