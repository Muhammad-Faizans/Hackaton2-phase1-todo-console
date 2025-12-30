import sys
import os
from typing import List
import colorama
from colorama import Fore, Back, Style
import inquirer

# Initialize colorama
colorama.init()

# Add the project root to the path so imports work correctly
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.services.task_service import TaskService
from src.models.task import Task
from src.cli.commands.task_commands import TaskCommands


class TodoApp:
    """
    Console interface for the Todo Application MVP.
    """

    def __init__(self, task_service: TaskService = None):
        """
        Initialize the TodoApp with a task service.

        Args:
            task_service: TaskService instance (defaults to new instance)
        """
        self.task_service = task_service or TaskService()
        self.commands = TaskCommands(self.task_service)

    def run(self) -> None:
        """
        Run the main application loop.
        """
        self._print_header("Welcome to the Professional Todo Application MVP!")

        while True:
            try:
                # Show the main menu with arrow key navigation
                questions = [
                    inquirer.List('action',
                                 message="Select an action",
                                 choices=[
                                     'Add Task',
                                     'List Tasks',
                                     'Update Task',
                                     'Toggle Task Completion',
                                     'Delete Task',
                                     'Search Tasks',
                                     'Tag Operations',
                                     'Filter Tasks',
                                     'Sort Tasks',
                                     'Due Date Operations',
                                     'Recurrence Operations',
                                     'Reminder Operations',
                                     'Help',
                                     'Exit'
                                 ],
                                 carousel=True  # Enable carousel for continuous scrolling
                                ),
                ]

                answers = inquirer.prompt(questions)

                if not answers:  # User pressed Ctrl+C
                    self._print_success("\nGoodbye!")
                    break

                action = answers['action'].lower()

                if action == 'add task':
                    self.commands.handle_add_interactive()
                elif action == 'list tasks':
                    self.commands.handle_list()
                elif action == 'update task':
                    self.commands.handle_update_interactive()
                elif action == 'toggle task completion':
                    self.commands.handle_complete_interactive()
                elif action == 'delete task':
                    self.commands.handle_delete_interactive()
                elif action == 'search tasks':
                    self.commands.handle_search_interactive()
                elif action == 'tag operations':
                    self.commands.handle_tag_interactive()
                elif action == 'filter tasks':
                    self.commands.handle_filter_interactive()
                elif action == 'sort tasks':
                    self.commands.handle_sort_interactive()
                elif action == 'due date operations':
                    self.commands.handle_due_date_interactive()
                elif action == 'recurrence operations':
                    self.commands.handle_recurrence_interactive()
                elif action == 'reminder operations':
                    self.commands.handle_reminder_interactive()
                elif action == 'help':
                    self.show_help()
                elif action == 'exit':
                    self._print_success("Goodbye!")
                    break

            except KeyboardInterrupt:
                self._print_success("\nGoodbye!")
                break
            except Exception as e:
                self._print_error(f"Error: {e}")

    def _print_header(self, text: str) -> None:
        """Print a header with styling."""
        print(f"{Back.BLUE}{Fore.WHITE}{Style.BRIGHT} {text} {Style.RESET_ALL}")

    def _print_success(self, text: str) -> None:
        """Print success message with styling."""
        print(f"{Fore.GREEN}{Style.BRIGHT}{text}{Style.RESET_ALL}")

    def _print_error(self, text: str) -> None:
        """Print error message with styling."""
        print(f"{Fore.RED}{Style.BRIGHT}{text}{Style.RESET_ALL}")

    def _print_info(self, text: str) -> None:
        """Print info message with styling."""
        print(f"{Fore.CYAN}{text}{Style.RESET_ALL}")

    def _print_warning(self, text: str) -> None:
        """Print warning message with styling."""
        print(f"{Fore.YELLOW}{text}{Style.RESET_ALL}")

    def show_help(self) -> None:
        """
        Display help information for available commands.
        """
        print(f"\n{Fore.MAGENTA}{Style.BRIGHT}Available commands:{Style.RESET_ALL}")
        print(f"  {Fore.YELLOW}Add Task{Style.RESET_ALL} - Add a new task (interactive)")
        print(f"  {Fore.YELLOW}List Tasks{Style.RESET_ALL} - List all tasks")
        print(f"  {Fore.YELLOW}Update Task{Style.RESET_ALL} - Update a task (interactive)")
        print(f"  {Fore.YELLOW}Toggle Task Completion{Style.RESET_ALL} - Toggle completion status of a task (interactive)")
        print(f"  {Fore.YELLOW}Delete Task{Style.RESET_ALL} - Delete a task (interactive)")
        print(f"  {Fore.YELLOW}Help{Style.RESET_ALL} - Show this help message")
        print(f"  {Fore.YELLOW}Exit{Style.RESET_ALL} - Exit the application")

    def handle_add_interactive(self) -> None:
        """
        Handle the add command interactively.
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

            task = self.task_service.create_task(title, description)
            self._print_success(f"Task added successfully with ID {task.id}")

        except Exception as e:
            self._print_error(f"Error adding task: {e}")

    def handle_list(self) -> None:
        """
        Handle the list command.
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
                print(f"  {status_color}[{status_symbol}]{Style.RESET_ALL} {Fore.YELLOW}ID: {task.id}{Style.RESET_ALL} - {task.title}")
                if task.description:
                    print(f"      {Fore.WHITE}Description: {task.description}{Style.RESET_ALL}")

        except Exception as e:
            self._print_error(f"Error listing tasks: {e}")

    def handle_update_interactive(self) -> None:
        """
        Handle the update command interactively.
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
            try:
                current_task = self.task_service.get_task(task_id)
                print(f"{Fore.CYAN}Current task: {current_task.title}{Style.RESET_ALL}")
                if current_task.description:
                    print(f"{Fore.CYAN}Current description: {current_task.description}{Style.RESET_ALL}")
            except Exception:
                self._print_error(f"Task with ID {task_id} does not exist!")
                return

            title = input(f"{Fore.GREEN}Enter new title (press Enter to keep current): {Style.RESET_ALL}").strip()
            if not title:
                title = None  # Keep current title

            description = input(f"{Fore.GREEN}Enter new description (press Enter to keep current): {Style.RESET_ALL}").strip()
            if not description:
                description = None  # Keep current description

            # If both are empty strings, set them to None to keep current values
            if title == "":
                title = None
            if description == "":
                description = None

            task = self.task_service.update_task(task_id, title, description)
            self._print_success(f"Task {task.id} updated successfully")

        except Exception as e:
            self._print_error(f"Error updating task: {e}")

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
            status = "completed" if task.completed else "incomplete"
            self._print_success(f"Task {task.id} marked as {status}")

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

            # Confirm deletion
            try:
                task = self.task_service.get_task(task_id)
                confirm = input(f"{Fore.RED}Are you sure you want to delete task '{task.title}'? (y/N): {Style.RESET_ALL}").strip().lower()
                if confirm != 'y':
                    print(f"{Fore.YELLOW}Deletion cancelled.{Style.RESET_ALL}")
                    return
            except Exception:
                self._print_error(f"Task with ID {task_id} does not exist!")
                return

            self.task_service.delete_task(task_id)
            self._print_success(f"Task {task_id} deleted successfully")

        except Exception as e:
            self._print_error(f"Error deleting task: {e}")


def main():
    """
    Main entry point for the application.
    """
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()