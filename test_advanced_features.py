#!/usr/bin/env python3
"""
Test script to verify the advanced features of the Todo application.
"""
import os
import sys
import json
from datetime import datetime, timedelta

# Add the project root to the path so imports work correctly
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from src.services.task_service import TaskService
from src.models.task import Task


def test_basic_functionality():
    """Test basic task operations."""
    print("Testing basic functionality...")
    
    # Create a task service instance
    service = TaskService("test_tasks.json")
    
    # Create a task
    task = service.create_task(
        title="Test Task",
        description="This is a test task",
        priority="high"
    )
    print(f"Created task: ID={task.id}, Title='{task.title}', Priority='{task.priority}'")
    
    # List all tasks
    tasks = service.get_all_tasks()
    print(f"Total tasks: {len(tasks)}")
    
    # Update task priority
    updated_task = service.update_task_priority(task.id, "low")
    print(f"Updated task priority: {updated_task.priority}")
    
    # Clean up
    service.delete_task(task.id)
    print("Basic functionality test completed.\n")


def test_tags():
    """Test tag functionality."""
    print("Testing tags functionality...")
    
    service = TaskService("test_tasks.json")
    
    # Create a task with tags
    task = service.create_task(
        title="Tag Test Task",
        description="Task for testing tags",
        tags=["work", "important"]
    )
    print(f"Created task with tags: {task.tags}")
    
    # Add another tag
    service.add_task_tag(task.id, "urgent")
    updated_task = service.get_task(task.id)
    print(f"Added tag, now tags are: {updated_task.tags}")
    
    # Remove a tag
    service.remove_task_tag(task.id, "work")
    updated_task = service.get_task(task.id)
    print(f"Removed 'work' tag, now tags are: {updated_task.tags}")
    
    # Clean up
    service.delete_task(task.id)
    print("Tags functionality test completed.\n")


def test_search():
    """Test search functionality."""
    print("Testing search functionality...")
    
    service = TaskService("test_tasks.json")
    
    # Create tasks
    task1 = service.create_task(title="Meeting with team", description="Discuss project")
    task2 = service.create_task(title="Buy groceries", description="Milk and bread")
    task3 = service.create_task(title="Code review", description="Review team's code")
    
    # Search for tasks
    results = service.search_tasks("team")
    print(f"Search results for 'team': {len(results)} tasks found")
    
    results = service.search_tasks("code")
    print(f"Search results for 'code': {len(results)} tasks found")
    
    # Clean up
    for task in [task1, task2, task3]:
        service.delete_task(task.id)
    print("Search functionality test completed.\n")


def test_filtering():
    """Test filtering functionality."""
    print("Testing filtering functionality...")
    
    service = TaskService("test_tasks.json")
    
    # Create tasks with different priorities
    task1 = service.create_task(title="High priority task", priority="high")
    task2 = service.create_task(title="Medium priority task", priority="medium")
    task3 = service.create_task(title="Low priority task", priority="low")
    
    # Filter by priority
    high_priority_tasks = service.filter_tasks(priority="high")
    print(f"High priority tasks: {len(high_priority_tasks)}")
    
    # Filter by completion status
    incomplete_tasks = service.filter_tasks(completed=False)
    print(f"Incomplete tasks: {len(incomplete_tasks)}")
    
    # Clean up
    for task in [task1, task2, task3]:
        service.delete_task(task.id)
    print("Filtering functionality test completed.\n")


def test_sorting():
    """Test sorting functionality."""
    print("Testing sorting functionality...")
    
    service = TaskService("test_tasks.json")
    
    # Create tasks with different priorities
    task1 = service.create_task(title="Task C", priority="low")
    task2 = service.create_task(title="Task A", priority="high")
    task3 = service.create_task(title="Task B", priority="medium")
    
    # Sort by priority
    sorted_tasks = service.sort_tasks(sort_field="priority", sort_order="asc")
    print(f"Tasks sorted by priority (asc): {[t.title for t in sorted_tasks]}")
    
    # Sort by title
    sorted_tasks = service.sort_tasks(sort_field="title", sort_order="asc")
    print(f"Tasks sorted by title (asc): {[t.title for t in sorted_tasks]}")
    
    # Clean up
    for task in [task1, task2, task3]:
        service.delete_task(task.id)
    print("Sorting functionality test completed.\n")


def test_due_dates():
    """Test due date functionality."""
    print("Testing due dates functionality...")
    
    service = TaskService("test_tasks.json")
    
    # Create a task with a due date
    future_date = (datetime.now() + timedelta(days=1)).isoformat()
    task = service.create_task(
        title="Task with due date",
        due_date=future_date
    )
    print(f"Created task with due date: {task.due_date}")
    
    # Filter tasks with due dates
    tasks_with_due_dates = service.filter_tasks(has_due_date=True)
    print(f"Tasks with due dates: {len(tasks_with_due_dates)}")
    
    # Clean up
    service.delete_task(task.id)
    print("Due dates functionality test completed.\n")


def main():
    """Run all tests."""
    print("Starting tests for advanced Todo features...\n")
    
    test_basic_functionality()
    test_tags()
    test_search()
    test_filtering()
    test_sorting()
    test_due_dates()
    
    print("All tests completed successfully!")


if __name__ == "__main__":
    main()