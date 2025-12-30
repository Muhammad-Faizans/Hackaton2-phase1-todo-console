import json
import os
from typing import List, Dict, Any
from src.models.task import Task


class TaskStorage:
    """
    Handles persistence of tasks to and from a JSON file.
    """
    
    def __init__(self, file_path: str = "tasks.json"):
        """
        Initialize the storage with a file path.
        
        Args:
            file_path: Path to the JSON file for storing tasks
        """
        self.file_path = file_path
        self.ensure_file_exists()
    
    def ensure_file_exists(self) -> None:
        """
        Ensure the storage file exists, creating it with an empty array if it doesn't.
        """
        if not os.path.exists(self.file_path):
            with open(self.file_path, 'w') as f:
                json.dump([], f)
    
    def load_tasks(self) -> List[Task]:
        """
        Load all tasks from the storage file.
        
        Returns:
            List of Task objects
        """
        try:
            with open(self.file_path, 'r') as f:
                data = json.load(f)
            
            tasks = []
            for item in data:
                task = Task.from_dict(item)
                tasks.append(task)
            
            return tasks
        except FileNotFoundError:
            # If file doesn't exist, return empty list
            return []
        except json.JSONDecodeError:
            # If file is corrupted, return empty list
            return []
    
    def save_tasks(self, tasks: List[Task]) -> None:
        """
        Save all tasks to the storage file.
        
        Args:
            tasks: List of Task objects to save
        """
        data = [task.to_dict() for task in tasks]
        with open(self.file_path, 'w') as f:
            json.dump(data, f, indent=2)
    
    def add_task(self, task: Task) -> None:
        """
        Add a single task to storage.
        
        Args:
            task: Task object to add
        """
        tasks = self.load_tasks()
        tasks.append(task)
        self.save_tasks(tasks)
    
    def update_task(self, task_id: int, updated_task: Task) -> bool:
        """
        Update a task in storage.
        
        Args:
            task_id: ID of the task to update
            updated_task: Updated Task object
            
        Returns:
            True if task was updated, False if task was not found
        """
        tasks = self.load_tasks()
        for i, task in enumerate(tasks):
            if task.id == task_id:
                tasks[i] = updated_task
                self.save_tasks(tasks)
                return True
        return False
    
    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task from storage.
        
        Args:
            task_id: ID of the task to delete
            
        Returns:
            True if task was deleted, False if task was not found
        """
        tasks = self.load_tasks()
        original_length = len(tasks)
        tasks = [task for task in tasks if task.id != task_id]
        
        if len(tasks) < original_length:
            self.save_tasks(tasks)
            return True
        return False