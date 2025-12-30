"""
Task command handlers for the CLI interface.
"""
from typing import Optional
import inquirer
from colorama import Fore, Style
from src.services.task_service import TaskService
from src.models.task import Task


class TaskCommands:
    """
    Command handlers for task-related operations in the CLI.
    """
    
    def __init__(self, task_service: TaskService):
        """
        Initialize with a task service instance.
        
        Args:
            task_service: TaskService instance to use for operations
        """
        self.task_service = task_service
    
    def handle_add_interactive(self) -> None:
        """
        Handle the add command interactively with advanced options.
        """
        try:
            print(f"\n{Fore.CYAN}Adding a new task{Style.RESET_ALL}")

            title = input(f"{Fore.GREEN}Enter task title: {Style.RESET_ALL}").strip()
            if not title:
                self._print_error("Title cannot be empty!")
                return

            description = input(f"{Fore.GREEN}Enter task description (optional, press Enter to skip): {Style.RESET_ALL}").strip()
            if not description:
                description = None

            # Ask for priority
            priority_choices = ['high', 'medium', 'low']
            priority_question = [
                inquirer.List('priority',
                             message="Select priority level",
                             choices=priority_choices,
                             default='medium')
            ]
            priority_answer = inquirer.prompt(priority_question)
            priority = priority_answer['priority'] if priority_answer else 'medium'

            # Ask for tags
            tags_input = input(f"{Fore.GREEN}Enter tags separated by commas (optional, press Enter to skip): {Style.RESET_ALL}").strip()
            tags = None
            if tags_input:
                tags = [tag.strip() for tag in tags_input.split(',') if tag.strip()]

            # Ask for due date
            due_date = input(f"{Fore.GREEN}Enter due date (YYYY-MM-DDTHH:MM:SS format, optional, press Enter to skip): {Style.RESET_ALL}").strip()
            if not due_date:
                due_date = None

            task = self.task_service.create_task(
                title=title,
                description=description,
                priority=priority,
                tags=tags,
                due_date=due_date
            )
            self._print_success(f"Task added successfully with ID {task.id}")

        except Exception as e:
            self._print_error(f"Error adding task: {e}")

    def handle_list(self) -> None:
        """
        Handle the list command with advanced display options.
        """
        try:
            tasks = self.task_service.get_all_tasks()

            if not tasks:
                self._print_info("No tasks found.")
                return

            print(f"\n{Fore.CYAN}{Style.BRIGHT}Task List:{Style.RESET_ALL}")
            for i, task in enumerate(tasks, 1):
                status_symbol = "✓" if task.completed else "○"
                status_color = Fore.GREEN if task.completed else Fore.RED
                
                # Priority indicator
                priority_indicator = ""
                if task.priority == "high":
                    priority_indicator = f"{Fore.RED}[HIGH]{Style.RESET_ALL}"
                elif task.priority == "medium":
                    priority_indicator = f"{Fore.YELLOW}[MEDIUM]{Style.RESET_ALL}"
                elif task.priority == "low":
                    priority_indicator = f"{Fore.BLUE}[LOW]{Style.RESET_ALL}"
                
                print(f"  {status_color}[{status_symbol}]{Style.RESET_ALL} {priority_indicator} {Fore.YELLOW}ID: {task.id}{Style.RESET_ALL} - {task.title}")
                
                if task.description:
                    print(f"      {Fore.WHITE}Description: {task.description}{Style.RESET_ALL}")
                
                if task.tags:
                    print(f"      {Fore.MAGENTA}Tags: {', '.join(task.tags)}{Style.RESET_ALL}")
                
                if task.due_date:
                    print(f"      {Fore.CYAN}Due: {task.due_date}{Style.RESET_ALL}")

        except Exception as e:
            self._print_error(f"Error listing tasks: {e}")

    def handle_update_interactive(self) -> None:
        """
        Handle the update command interactively with advanced options.
        """
        try:
            print(f"\n{Fore.CYAN}Updating a task{Style.RESET_ALL}")

            task_id_input = input(f"{Fore.GREEN}Enter task ID to update: {Style.RESET_ALL}").strip()
            if not task_id_input:
                self._print_error("Task ID cannot be empty!")
                return

            try:
                task_id = int(task_id_input)
            except ValueError:
                self._print_error("Task ID must be a number!")
                return

            # Get the current task to show current values
            current_task = self.task_service.get_task(task_id)
            if not current_task:
                self._print_error(f"Task with ID {task_id} does not exist!")
                return

            print(f"{Fore.CYAN}Current task: {current_task.title}{Style.RESET_ALL}")
            print(f"{Fore.CYAN}Current priority: {current_task.priority}{Style.RESET_ALL}")
            if current_task.description:
                print(f"{Fore.CYAN}Current description: {current_task.description}{Style.RESET_ALL}")
            if current_task.tags:
                print(f"{Fore.CYAN}Current tags: {', '.join(current_task.tags)}{Style.RESET_ALL}")

            title = input(f"{Fore.GREEN}Enter new title (press Enter to keep current): {Style.RESET_ALL}").strip()
            if title == "":
                title = None  # Keep current title

            description = input(f"{Fore.GREEN}Enter new description (press Enter to keep current): {Style.RESET_ALL}").strip()
            if description == "":
                description = None  # Keep current description

            # Ask for priority
            change_priority = input(f"{Fore.GREEN}Change priority? (y/N): {Style.RESET_ALL}").strip().lower()
            priority = None
            if change_priority == 'y':
                priority_choices = ['high', 'medium', 'low']
                priority_question = [
                    inquirer.List('priority',
                                 message="Select new priority level",
                                 choices=priority_choices,
                                 default=current_task.priority)
                ]
                priority_answer = inquirer.prompt(priority_question)
                priority = priority_answer['priority'] if priority_answer else current_task.priority

            # Ask for tags
            change_tags = input(f"{Fore.GREEN}Change tags? (y/N): {Style.RESET_ALL}").strip().lower()
            tags = None
            if change_tags == 'y':
                tags_input = input(f"{Fore.GREEN}Enter new tags separated by commas (press Enter to clear): {Style.RESET_ALL}").strip()
                if tags_input:
                    tags = [tag.strip() for tag in tags_input.split(',') if tag.strip()]
                else:
                    tags = []  # Clear tags

            # Ask for due date
            change_due_date = input(f"{Fore.GREEN}Change due date? (y/N): {Style.RESET_ALL}").strip().lower()
            due_date = None
            if change_due_date == 'y':
                due_date_input = input(f"{Fore.GREEN}Enter new due date (YYYY-MM-DDTHH:MM:SS format, press Enter to clear): {Style.RESET_ALL}").strip()
                if due_date_input:
                    due_date = due_date_input
                else:
                    due_date = None  # Clear due date

            # Prepare update parameters
            update_params = {}
            if title is not None:
                update_params['title'] = title
            if description is not None:
                update_params['description'] = description
            if priority is not None:
                update_params['priority'] = priority
            if tags is not None:
                update_params['tags'] = tags
            if due_date is not None:
                update_params['due_date'] = due_date

            if update_params:
                task = self.task_service.update_task(task_id, **update_params)
                if task:
                    self._print_success(f"Task {task.id} updated successfully")
                else:
                    self._print_error("Failed to update task")
            else:
                self._print_info("No changes made to the task")

        except Exception as e:
            self._print_error(f"Error updating task: {e}")

    def handle_tag_interactive(self) -> None:
        """
        Handle tag-related operations interactively.
        """
        try:
            print(f"\n{Fore.CYAN}Tag operations{Style.RESET_ALL}")

            # Ask for operation type
            operation_choices = ['add', 'remove', 'list']
            operation_question = [
                inquirer.List('operation',
                             message="Select tag operation",
                             choices=operation_choices)
            ]
            operation_answer = inquirer.prompt(operation_question)
            operation = operation_answer['operation'] if operation_answer else None

            if not operation:
                return

            if operation in ['add', 'remove']:
                task_id_input = input(f"{Fore.GREEN}Enter task ID: {Style.RESET_ALL}").strip()
                if not task_id_input:
                    self._print_error("Task ID cannot be empty!")
                    return

                try:
                    task_id = int(task_id_input)
                except ValueError:
                    self._print_error("Task ID must be a number!")
                    return

                tag = input(f"{Fore.GREEN}Enter tag: {Style.RESET_ALL}").strip()
                if not tag:
                    self._print_error("Tag cannot be empty!")
                    return

                if operation == 'add':
                    task = self.task_service.add_task_tag(task_id, tag)
                    if task:
                        self._print_success(f"Tag '{tag}' added to task {task_id}")
                    else:
                        self._print_error(f"Failed to add tag to task {task_id}")
                elif operation == 'remove':
                    task = self.task_service.remove_task_tag(task_id, tag)
                    if task:
                        self._print_success(f"Tag '{tag}' removed from task {task_id}")
                    else:
                        self._print_error(f"Failed to remove tag from task {task_id}")
            elif operation == 'list':
                # List all tasks with specific tag
                tag = input(f"{Fore.GREEN}Enter tag to filter by: {Style.RESET_ALL}").strip()
                if not tag:
                    self._print_error("Tag cannot be empty!")
                    return

                tasks = self.task_service.filter_tasks(tags=[tag])
                if not tasks:
                    self._print_info(f"No tasks found with tag '{tag}'")
                    return

                print(f"\n{Fore.CYAN}{Style.BRIGHT}Tasks with tag '{tag}':{Style.RESET_ALL}")
                for i, task in enumerate(tasks, 1):
                    status_symbol = "✓" if task.completed else "○"
                    status_color = Fore.GREEN if task.completed else Fore.RED
                    print(f"  {status_color}[{status_symbol}]{Style.RESET_ALL} {Fore.YELLOW}ID: {task.id}{Style.RESET_ALL} - {task.title}")

        except Exception as e:
            self._print_error(f"Error with tag operation: {e}")

    def handle_search_interactive(self) -> None:
        """
        Handle the search command interactively.
        """
        try:
            print(f"\n{Fore.CYAN}Searching for tasks{Style.RESET_ALL}")

            query = input(f"{Fore.GREEN}Enter search query: {Style.RESET_ALL}").strip()
            if not query:
                self._print_error("Search query cannot be empty!")
                return

            tasks = self.task_service.search_tasks(query)

            if not tasks:
                self._print_info("No tasks found matching your query.")
                return

            print(f"\n{Fore.CYAN}{Style.BRIGHT}Search results for '{query}':{Style.RESET_ALL}")
            for i, task in enumerate(tasks, 1):
                status_symbol = "✓" if task.completed else "○"
                status_color = Fore.GREEN if task.completed else Fore.RED

                # Priority indicator
                priority_indicator = ""
                if task.priority == "high":
                    priority_indicator = f"{Fore.RED}[HIGH]{Style.RESET_ALL}"
                elif task.priority == "medium":
                    priority_indicator = f"{Fore.YELLOW}[MEDIUM]{Style.RESET_ALL}"
                elif task.priority == "low":
                    priority_indicator = f"{Fore.BLUE}[LOW]{Style.RESET_ALL}"

                print(f"  {status_color}[{status_symbol}]{Style.RESET_ALL} {priority_indicator} {Fore.YELLOW}ID: {task.id}{Style.RESET_ALL} - {task.title}")

                if task.description:
                    print(f"      {Fore.WHITE}Description: {task.description}{Style.RESET_ALL}")

                if task.tags:
                    print(f"      {Fore.MAGENTA}Tags: {', '.join(task.tags)}{Style.RESET_ALL}")

                if task.due_date:
                    print(f"      {Fore.CYAN}Due: {task.due_date}{Style.RESET_ALL}")

        except Exception as e:
            self._print_error(f"Error searching tasks: {e}")

    def handle_filter_interactive(self) -> None:
        """
        Handle the filter command interactively.
        """
        try:
            print(f"\n{Fore.CYAN}Filtering tasks{Style.RESET_ALL}")

            # Ask for filter criteria
            print(f"{Fore.GREEN}Filter options (press Enter to skip):{Style.RESET_ALL}")

            # Completion status filter
            completed_input = input(f"  Completion status (true/false, Enter to skip): ").strip().lower()
            completed = None
            if completed_input in ['true', 'false']:
                completed = completed_input == 'true'

            # Priority filter
            priority = input(f"  Priority (high/medium/low, Enter to skip): ").strip().lower()
            if priority not in ['high', 'medium', 'low']:
                priority = None  # Reset to None if invalid input

            # Tags filter
            tags_input = input(f"  Tags (comma-separated, Enter to skip): ").strip()
            tags = None
            if tags_input:
                tags = [tag.strip() for tag in tags_input.split(',') if tag.strip()]

            # Due date presence filter
            has_due_date_input = input(f"  Has due date? (true/false, Enter to skip): ").strip().lower()
            has_due_date = None
            if has_due_date_input in ['true', 'false']:
                has_due_date = has_due_date_input == 'true'

            # Apply filters
            tasks = self.task_service.filter_tasks(
                completed=completed,
                priority=priority,
                tags=tags,
                has_due_date=has_due_date
            )

            if not tasks:
                self._print_info("No tasks found matching your filters.")
                return

            print(f"\n{Fore.CYAN}{Style.BRIGHT}Filtered tasks:{Style.RESET_ALL}")
            for i, task in enumerate(tasks, 1):
                status_symbol = "✓" if task.completed else "○"
                status_color = Fore.GREEN if task.completed else Fore.RED

                # Priority indicator
                priority_indicator = ""
                if task.priority == "high":
                    priority_indicator = f"{Fore.RED}[HIGH]{Style.RESET_ALL}"
                elif task.priority == "medium":
                    priority_indicator = f"{Fore.YELLOW}[MEDIUM]{Style.RESET_ALL}"
                elif task.priority == "low":
                    priority_indicator = f"{Fore.BLUE}[LOW]{Style.RESET_ALL}"

                print(f"  {status_color}[{status_symbol}]{Style.RESET_ALL} {priority_indicator} {Fore.YELLOW}ID: {task.id}{Style.RESET_ALL} - {task.title}")

                if task.description:
                    print(f"      {Fore.WHITE}Description: {task.description}{Style.RESET_ALL}")

                if task.tags:
                    print(f"      {Fore.MAGENTA}Tags: {', '.join(task.tags)}{Style.RESET_ALL}")

                if task.due_date:
                    print(f"      {Fore.CYAN}Due: {task.due_date}{Style.RESET_ALL}")

        except Exception as e:
            self._print_error(f"Error filtering tasks: {e}")

    def handle_sort_interactive(self) -> None:
        """
        Handle the sort command interactively.
        """
        try:
            print(f"\n{Fore.CYAN}Sorting tasks{Style.RESET_ALL}")

            # Ask for sort field
            sort_field_choices = ['title', 'priority', 'due_date']
            sort_field_question = [
                inquirer.List('sort_field',
                             message="Select field to sort by",
                             choices=sort_field_choices)
            ]
            sort_field_answer = inquirer.prompt(sort_field_question)
            sort_field = sort_field_answer['sort_field'] if sort_field_answer else 'title'

            # Ask for sort order
            sort_order_choices = ['asc', 'desc']
            sort_order_question = [
                inquirer.List('sort_order',
                             message="Select sort order",
                             choices=sort_order_choices)
            ]
            sort_order_answer = inquirer.prompt(sort_order_question)
            sort_order = sort_order_answer['sort_order'] if sort_order_answer else 'asc'

            # Apply sorting
            tasks = self.task_service.sort_tasks(sort_field=sort_field, sort_order=sort_order)

            if not tasks:
                self._print_info("No tasks to display.")
                return

            print(f"\n{Fore.CYAN}{Style.BRIGHT}Sorted tasks ({sort_field} - {sort_order}):{Style.RESET_ALL}")
            for i, task in enumerate(tasks, 1):
                status_symbol = "✓" if task.completed else "○"
                status_color = Fore.GREEN if task.completed else Fore.RED

                # Priority indicator
                priority_indicator = ""
                if task.priority == "high":
                    priority_indicator = f"{Fore.RED}[HIGH]{Style.RESET_ALL}"
                elif task.priority == "medium":
                    priority_indicator = f"{Fore.YELLOW}[MEDIUM]{Style.RESET_ALL}"
                elif task.priority == "low":
                    priority_indicator = f"{Fore.BLUE}[LOW]{Style.RESET_ALL}"

                print(f"  {status_color}[{status_symbol}]{Style.RESET_ALL} {priority_indicator} {Fore.YELLOW}ID: {task.id}{Style.RESET_ALL} - {task.title}")

                if task.description:
                    print(f"      {Fore.WHITE}Description: {task.description}{Style.RESET_ALL}")

                if task.tags:
                    print(f"      {Fore.MAGENTA}Tags: {', '.join(task.tags)}{Style.RESET_ALL}")

                if task.due_date:
                    print(f"      {Fore.CYAN}Due: {task.due_date}{Style.RESET_ALL}")

        except Exception as e:
            self._print_error(f"Error sorting tasks: {e}")

    def handle_due_date_interactive(self) -> None:
        """
        Handle due date-related operations interactively.
        """
        try:
            print(f"\n{Fore.CYAN}Due date operations{Style.RESET_ALL}")

            # Ask for operation type
            operation_choices = ['set', 'update', 'list upcoming']
            operation_question = [
                inquirer.List('operation',
                             message="Select due date operation",
                             choices=operation_choices)
            ]
            operation_answer = inquirer.prompt(operation_question)
            operation = operation_answer['operation'] if operation_answer else None

            if not operation:
                return

            if operation in ['set', 'update']:
                task_id_input = input(f"{Fore.GREEN}Enter task ID: {Style.RESET_ALL}").strip()
                if not task_id_input:
                    self._print_error("Task ID cannot be empty!")
                    return

                try:
                    task_id = int(task_id_input)
                except ValueError:
                    self._print_error("Task ID must be a number!")
                    return

                due_date = input(f"{Fore.GREEN}Enter due date (YYYY-MM-DDTHH:MM:SS format): {Style.RESET_ALL}").strip()
                if not due_date:
                    self._print_error("Due date cannot be empty!")
                    return

                # Update the task with the due date
                task = self.task_service.update_task(task_id, due_date=due_date)
                if task:
                    self._print_success(f"Due date set for task {task_id}")
                else:
                    self._print_error(f"Failed to set due date for task {task_id}")

            elif operation == 'list upcoming':
                # List tasks with due dates
                tasks = self.task_service.filter_tasks(has_due_date=True)

                if not tasks:
                    self._print_info("No tasks with due dates found.")
                    return

                print(f"\n{Fore.CYAN}{Style.BRIGHT}Tasks with due dates:{Style.RESET_ALL}")
                for i, task in enumerate(tasks, 1):
                    status_symbol = "✓" if task.completed else "○"
                    status_color = Fore.GREEN if task.completed else Fore.RED
                    print(f"  {status_color}[{status_symbol}]{Style.RESET_ALL} {Fore.YELLOW}ID: {task.id}{Style.RESET_ALL} - {task.title} - {Fore.CYAN}Due: {task.due_date}{Style.RESET_ALL}")

        except Exception as e:
            self._print_error(f"Error with due date operation: {e}")

    def handle_recurrence_interactive(self) -> None:
        """
        Handle recurrence-related operations interactively.
        """
        try:
            print(f"\n{Fore.CYAN}Recurrence operations{Style.RESET_ALL}")

            # Ask for operation type
            operation_choices = ['set', 'update', 'list recurring']
            operation_question = [
                inquirer.List('operation',
                             message="Select recurrence operation",
                             choices=operation_choices)
            ]
            operation_answer = inquirer.prompt(operation_question)
            operation = operation_answer['operation'] if operation_answer else None

            if not operation:
                return

            if operation in ['set', 'update']:
                task_id_input = input(f"{Fore.GREEN}Enter task ID: {Style.RESET_ALL}").strip()
                if not task_id_input:
                    self._print_error("Task ID cannot be empty!")
                    return

                try:
                    task_id = int(task_id_input)
                except ValueError:
                    self._print_error("Task ID must be a number!")
                    return

                # Get recurrence interval
                interval_choices = ['daily', 'weekly', 'monthly']
                interval_question = [
                    inquirer.List('interval',
                                 message="Select recurrence interval",
                                 choices=interval_choices)
                ]
                interval_answer = inquirer.prompt(interval_question)
                interval = interval_answer['interval'] if interval_answer else None

                if not interval:
                    self._print_error("Interval selection is required!")
                    return

                # Ask for end condition
                end_condition_type = input(f"{Fore.GREEN}End condition type (count/none, Enter for none): {Style.RESET_ALL}").strip().lower()

                recurrence = {
                    'interval': interval
                }

                if end_condition_type == 'count':
                    count_input = input(f"{Fore.GREEN}Number of occurrences: {Style.RESET_ALL}").strip()
                    try:
                        count = int(count_input)
                        recurrence['end_condition'] = {'count': count}
                    except ValueError:
                        self._print_error("Count must be a number!")
                        return

                # Update the task with the recurrence
                task = self.task_service.update_task(task_id, recurrence=recurrence)
                if task:
                    self._print_success(f"Recurrence set for task {task_id}")
                else:
                    self._print_error(f"Failed to set recurrence for task {task_id}")

            elif operation == 'list recurring':
                # List recurring tasks
                all_tasks = self.task_service.get_all_tasks()
                recurring_tasks = [task for task in all_tasks if task.recurrence]

                if not recurring_tasks:
                    self._print_info("No recurring tasks found.")
                    return

                print(f"\n{Fore.CYAN}{Style.BRIGHT}Recurring tasks:{Style.RESET_ALL}")
                for i, task in enumerate(recurring_tasks, 1):
                    status_symbol = "✓" if task.completed else "○"
                    status_color = Fore.GREEN if task.completed else Fore.RED
                    interval = task.recurrence.get('interval', 'unknown')
                    print(f"  {status_color}[{status_symbol}]{Style.RESET_ALL} {Fore.YELLOW}ID: {task.id}{Style.RESET_ALL} - {task.title} - {Fore.CYAN}Interval: {interval}{Style.RESET_ALL}")

        except Exception as e:
            self._print_error(f"Error with recurrence operation: {e}")

    def handle_reminder_interactive(self) -> None:
        """
        Handle reminder-related operations interactively.
        """
        try:
            print(f"\n{Fore.CYAN}Reminder operations{Style.RESET_ALL}")

            # Ask for operation type
            operation_choices = ['enable', 'disable', 'update', 'list active']
            operation_question = [
                inquirer.List('operation',
                             message="Select reminder operation",
                             choices=operation_choices)
            ]
            operation_answer = inquirer.prompt(operation_question)
            operation = operation_answer['operation'] if operation_answer else None

            if not operation:
                return

            if operation in ['enable', 'update']:
                task_id_input = input(f"{Fore.GREEN}Enter task ID: {Style.RESET_ALL}").strip()
                if not task_id_input:
                    self._print_error("Task ID cannot be empty!")
                    return

                try:
                    task_id = int(task_id_input)
                except ValueError:
                    self._print_error("Task ID must be a number!")
                    return

                reminder_time = input(f"{Fore.GREEN}Enter reminder time (YYYY-MM-DDTHH:MM:SS format): {Style.RESET_ALL}").strip()
                if not reminder_time:
                    self._print_error("Reminder time cannot be empty!")
                    return

                # Update the task with the reminder
                task = self.task_service.update_task_reminder(task_id, reminder_enabled=True, reminder_time=reminder_time)
                if task:
                    self._print_success(f"Reminder enabled for task {task_id}")
                else:
                    self._print_error(f"Failed to enable reminder for task {task_id}")

            elif operation == 'disable':
                task_id_input = input(f"{Fore.GREEN}Enter task ID: {Style.RESET_ALL}").strip()
                if not task_id_input:
                    self._print_error("Task ID cannot be empty!")
                    return

                try:
                    task_id = int(task_id_input)
                except ValueError:
                    self._print_error("Task ID must be a number!")
                    return

                # Disable the reminder
                task = self.task_service.update_task_reminder(task_id, reminder_enabled=False)
                if task:
                    self._print_success(f"Reminder disabled for task {task_id}")
                else:
                    self._print_error(f"Failed to disable reminder for task {task_id}")

            elif operation == 'list active':
                # In a real implementation, we would list active reminders
                # For now, we'll just show how many are active
                # This would require accessing the notification service directly
                print(f"{Fore.CYAN}Active reminders: {self.task_service.notification_service.get_active_reminders_count()}{Style.RESET_ALL}")

        except Exception as e:
            self._print_error(f"Error with reminder operation: {e}")

    def handle_complete_interactive(self) -> None:
        """
        Handle the complete command interactively.
        """
        try:
            print(f"\n{Fore.CYAN}Toggling task completion status{Style.RESET_ALL}")

            task_id_input = input(f"{Fore.GREEN}Enter task ID to toggle completion: {Style.RESET_ALL}").strip()
            if not task_id_input:
                self._print_error("Task ID cannot be empty!")
                return

            try:
                task_id = int(task_id_input)
            except ValueError:
                self._print_error("Task ID must be a number!")
                return

            task = self.task_service.toggle_task_completion(task_id)
            if task:
                status = "completed" if task.completed else "incomplete"
                self._print_success(f"Task {task.id} marked as {status}")
            else:
                self._print_error(f"Task with ID {task_id} does not exist!")

        except Exception as e:
            self._print_error(f"Error toggling task completion: {e}")

    def handle_delete_interactive(self) -> None:
        """
        Handle the delete command interactively.
        """
        try:
            print(f"\n{Fore.CYAN}Deleting a task{Style.RESET_ALL}")

            task_id_input = input(f"{Fore.GREEN}Enter task ID to delete: {Style.RESET_ALL}").strip()
            if not task_id_input:
                self._print_error("Task ID cannot be empty!")
                return

            try:
                task_id = int(task_id_input)
            except ValueError:
                self._print_error("Task ID must be a number!")
                return

            # Get task to show its details before deletion
            task = self.task_service.get_task(task_id)
            if not task:
                self._print_error(f"Task with ID {task_id} does not exist!")
                return

            confirm = input(f"{Fore.RED}Are you sure you want to delete task '{task.title}'? (y/N): {Style.RESET_ALL}").strip().lower()
            if confirm != 'y':
                print(f"{Fore.YELLOW}Deletion cancelled.{Style.RESET_ALL}")
                return

            self.task_service.delete_task(task_id)
            self._print_success(f"Task {task_id} deleted successfully")

        except Exception as e:
            self._print_error(f"Error deleting task: {e}")

    def _print_success(self, text: str) -> None:
        """Print success message with styling."""
        print(f"{Fore.GREEN}{Style.BRIGHT}{text}{Style.RESET_ALL}")

    def _print_error(self, text: str) -> None:
        """Print error message with styling."""
        print(f"{Fore.RED}{Style.BRIGHT}{text}{Style.RESET_ALL}")

    def _print_info(self, text: str) -> None:
        """Print info message with styling."""
        print(f"{Fore.CYAN}{text}{Style.RESET_ALL}")