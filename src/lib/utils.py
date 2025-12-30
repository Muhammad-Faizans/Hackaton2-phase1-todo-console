"""
Utility functions for the Todo application.
"""
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional
import re


def normalize_tag(tag: str) -> str:
    """
    Normalize a tag by trimming whitespace and converting to lowercase.
    
    Args:
        tag: The tag to normalize
        
    Returns:
        The normalized tag
    """
    return tag.strip().lower()


import time

def search_tasks(tasks: List[Dict[str, Any]], query: str) -> List[Dict[str, Any]]:
    """
    Search tasks by keyword in title and description.

    Args:
        tasks: List of task dictionaries
        query: Search query string

    Returns:
        List of matching task dictionaries
    """
    start_time = time.time()
    query = query.lower()
    results = []

    for task in tasks:
        title = task.get('title', '').lower()
        description = task.get('description', '').lower()

        if query in title or query in description:
            results.append(task)

    # Performance monitoring
    elapsed_time = (time.time() - start_time) * 1000  # Convert to milliseconds
    if elapsed_time > 200:  # Warn if search takes more than 200ms
        print(f"WARNING: Search operation took {elapsed_time:.2f}ms (threshold: 200ms)")

    return results


def filter_tasks(tasks: List[Dict[str, Any]], 
                completed: Optional[bool] = None,
                priority: Optional[str] = None,
                tags: Optional[List[str]] = None,
                has_due_date: Optional[bool] = None) -> List[Dict[str, Any]]:
    """
    Filter tasks by various criteria.
    
    Args:
        tasks: List of task dictionaries
        completed: Filter by completion status
        priority: Filter by priority level
        tags: Filter by tags (tasks must have all specified tags)
        has_due_date: Filter by presence of due date
        
    Returns:
        List of filtered task dictionaries
    """
    results = []
    
    for task in tasks:
        # Check completion status
        if completed is not None and task.get('completed') != completed:
            continue
            
        # Check priority
        if priority is not None and task.get('priority') != priority:
            continue
            
        # Check tags (all specified tags must be present)
        if tags:
            task_tags = set(task.get('tags', []))
            query_tags = set([normalize_tag(tag) for tag in tags])
            if not query_tags.issubset(task_tags):
                continue
                
        # Check for due date presence
        if has_due_date is not None:
            has_task_due_date = task.get('due_date') is not None
            if has_due_date != has_task_due_date:
                continue
                
        results.append(task)
    
    return results


def sort_tasks(tasks: List[Dict[str, Any]], 
              sort_field: str = 'title', 
              sort_order: str = 'asc') -> List[Dict[str, Any]]:
    """
    Sort tasks by specified field.
    
    Args:
        tasks: List of task dictionaries
        sort_field: Field to sort by ('title', 'priority', 'due_date')
        sort_order: Sort order ('asc' or 'desc')
        
    Returns:
        List of sorted task dictionaries
    """
    # Define priority order for sorting
    priority_order = {'high': 0, 'medium': 1, 'low': 2}
    
    def sort_key(task):
        value = task.get(sort_field)
        
        if sort_field == 'priority':
            # Use priority_order for sorting priorities
            return priority_order.get(value, 3)  # Default to lowest priority if not found
        elif sort_field == 'due_date':
            # Sort by due date, with None values last
            if value is None:
                # Return a future date far in the future to sort None values last
                return datetime.max.isoformat()
            return value
        else:
            # For other fields, return the value itself
            return value or ''  # Use empty string for None values
    
    # Sort the tasks
    sorted_tasks = sorted(tasks, key=sort_key, reverse=(sort_order == 'desc'))
    
    return sorted_tasks


def calculate_next_occurrence(task: Dict[str, Any]) -> Optional[str]:
    """
    Calculate the next occurrence date for a recurring task.
    
    Args:
        task: Task dictionary with recurrence information
        
    Returns:
        ISO format string of next occurrence date or None if no recurrence
    """
    if not task.get('recurrence'):
        return None
    
    recurrence = task['recurrence']
    interval = recurrence.get('interval')
    last_completed = task.get('updated_at') or task.get('created_at')
    
    if not last_completed or not interval:
        return None
    
    try:
        last_date = datetime.fromisoformat(last_completed.replace('Z', '+00:00'))
    except ValueError:
        return None
    
    if interval == 'daily':
        next_date = last_date + timedelta(days=1)
    elif interval == 'weekly':
        next_date = last_date + timedelta(weeks=1)
    elif interval == 'monthly':
        # For monthly, we'll add 1 month (approximately 30 days)
        # In a full implementation, we'd handle month boundaries properly
        next_date = last_date + timedelta(days=30)
    else:
        return None
    
    return next_date.isoformat()


def is_recurrence_complete(task: Dict[str, Any]) -> bool:
    """
    Check if a recurring task has completed all its occurrences.
    
    Args:
        task: Task dictionary with recurrence information
        
    Returns:
        True if recurrence is complete, False otherwise
    """
    recurrence = task.get('recurrence', {})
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