"""Interactive menu interface for Task Manager"""

from task_manager.models import TaskManager
from task_manager.utils import (
    display_tasks, display_task_details, display_statistics,
    export_to_csv, export_to_json, validate_date, validate_priority, validate_status
)
from colorama import Fore, Style, init

init(autoreset=True)


class InteractiveMenu:
    def __init__(self):
        self.task_manager = TaskManager()

    def run(self):
        """Run the interactive menu"""
        while True:
            self.display_menu()
            choice = input(f"\n{Fore.CYAN}Choose an option (0-9): {Style.RESET_ALL}").strip()

            if choice == '0':
                print(f"\n{Fore.GREEN}Thank you for using Task Manager! Goodbye!{Style.RESET_ALL}\n")
                break
            elif choice == '1':
                self.add_task()
            elif choice == '2':
                self.list_tasks()
            elif choice == '3':
                self.view_task()
            elif choice == '4':
                self.update_task()
            elif choice == '5':
                self.complete_task()
            elif choice == '6':
                self.delete_task()
            elif choice == '7':
                self.search_tasks()
            elif choice == '8':
                self.export_tasks()
            elif choice == '9':
                self.show_statistics()
            else:
                print(f"{Fore.RED}Invalid option. Please try again.{Style.RESET_ALL}")

            input(f"\n{Fore.YELLOW}Press Enter to continue...{Style.RESET_ALL}")

    def display_menu(self):
        """Display the main menu"""
        print(f"\n{Fore.CYAN}{'='*50}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'TASK MANAGER':^50}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*50}{Style.RESET_ALL}")
        print(f"{Fore.GREEN}1.{Style.RESET_ALL} Add New Task")
        print(f"{Fore.GREEN}2.{Style.RESET_ALL} List All Tasks")
        print(f"{Fore.GREEN}3.{Style.RESET_ALL} View Task Details")
        print(f"{Fore.GREEN}4.{Style.RESET_ALL} Update Task")
        print(f"{Fore.GREEN}5.{Style.RESET_ALL} Mark Task as Complete")
        print(f"{Fore.GREEN}6.{Style.RESET_ALL} Delete Task")
        print(f"{Fore.GREEN}7.{Style.RESET_ALL} Search/Filter Tasks")
        print(f"{Fore.GREEN}8.{Style.RESET_ALL} Export Tasks")
        print(f"{Fore.GREEN}9.{Style.RESET_ALL} View Statistics")
        print(f"{Fore.RED}0.{Style.RESET_ALL} Exit")
        print(f"{Fore.CYAN}{'='*50}{Style.RESET_ALL}")

    def add_task(self):
        """Add a new task interactively"""
        print(f"\n{Fore.CYAN}--- Add New Task ---{Style.RESET_ALL}")

        title = input("Task title: ").strip()
        if not title:
            print(f"{Fore.RED}Title cannot be empty!{Style.RESET_ALL}")
            return

        description = input("Description (optional): ").strip()
        category = input("Category (optional): ").strip()

        priority = input("Priority (low/medium/high) [medium]: ").strip().lower() or 'medium'
        if not validate_priority(priority):
            print(f"{Fore.YELLOW}Invalid priority. Using 'medium'.{Style.RESET_ALL}")
            priority = 'medium'

        due_date = input("Due date (YYYY-MM-DD, optional): ").strip()
        if due_date and not validate_date(due_date):
            print(f"{Fore.YELLOW}Invalid date format. Skipping due date.{Style.RESET_ALL}")
            due_date = None

        task_id = self.task_manager.add_task(
            title=title,
            description=description,
            category=category,
            priority=priority,
            due_date=due_date
        )

        print(f"\n{Fore.GREEN}Task added successfully! ID: {task_id}{Style.RESET_ALL}")

    def list_tasks(self):
        """List all tasks with optional filters"""
        print(f"\n{Fore.CYAN}--- List Tasks ---{Style.RESET_ALL}")
        print("1. All tasks")
        print("2. Filter by status")
        print("3. Filter by category")
        print("4. Filter by priority")

        choice = input("\nChoose filter option [1]: ").strip() or '1'

        if choice == '1':
            tasks = self.task_manager.get_all_tasks()
        elif choice == '2':
            status = input("Status (pending/in_progress/completed/cancelled): ").strip().lower()
            tasks = self.task_manager.search_tasks(status=status)
        elif choice == '3':
            category = input("Category: ").strip()
            tasks = self.task_manager.search_tasks(category=category)
        elif choice == '4':
            priority = input("Priority (low/medium/high): ").strip().lower()
            tasks = self.task_manager.search_tasks(priority=priority)
        else:
            tasks = self.task_manager.get_all_tasks()

        print()
        display_tasks(tasks, show_description=False)

    def view_task(self):
        """View detailed task information"""
        print(f"\n{Fore.CYAN}--- View Task Details ---{Style.RESET_ALL}")
        try:
            task_id = int(input("Enter task ID: ").strip())
            task = self.task_manager.get_task_by_id(task_id)
            display_task_details(task)
        except ValueError:
            print(f"{Fore.RED}Invalid task ID!{Style.RESET_ALL}")

    def update_task(self):
        """Update an existing task"""
        print(f"\n{Fore.CYAN}--- Update Task ---{Style.RESET_ALL}")

        try:
            task_id = int(input("Enter task ID: ").strip())
            task = self.task_manager.get_task_by_id(task_id)

            if not task:
                print(f"{Fore.RED}Task not found!{Style.RESET_ALL}")
                return

            print(f"\nCurrent task: {task.title}")
            print("Leave blank to keep current value\n")

            title = input(f"New title [{task.title}]: ").strip()
            description = input(f"New description [{task.description}]: ").strip()
            category = input(f"New category [{task.category}]: ").strip()
            priority = input(f"New priority [{task.priority}]: ").strip().lower()
            status = input(f"New status [{task.status}]: ").strip().lower()
            due_date = input(f"New due date [{task.due_date or 'none'}]: ").strip()

            update_data = {}
            if title:
                update_data['title'] = title
            if description:
                update_data['description'] = description
            if category:
                update_data['category'] = category
            if priority and validate_priority(priority):
                update_data['priority'] = priority
            if status and validate_status(status):
                update_data['status'] = status
            if due_date and validate_date(due_date):
                update_data['due_date'] = due_date

            if update_data:
                self.task_manager.update_task(task_id, **update_data)
                print(f"\n{Fore.GREEN}Task updated successfully!{Style.RESET_ALL}")
            else:
                print(f"\n{Fore.YELLOW}No updates made.{Style.RESET_ALL}")

        except ValueError:
            print(f"{Fore.RED}Invalid task ID!{Style.RESET_ALL}")

    def complete_task(self):
        """Mark a task as completed"""
        print(f"\n{Fore.CYAN}--- Mark Task as Complete ---{Style.RESET_ALL}")

        try:
            task_id = int(input("Enter task ID: ").strip())
            task = self.task_manager.get_task_by_id(task_id)

            if not task:
                print(f"{Fore.RED}Task not found!{Style.RESET_ALL}")
                return

            self.task_manager.update_task(task_id, status='completed')
            print(f"\n{Fore.GREEN}Task marked as completed!{Style.RESET_ALL}")

        except ValueError:
            print(f"{Fore.RED}Invalid task ID!{Style.RESET_ALL}")

    def delete_task(self):
        """Delete a task"""
        print(f"\n{Fore.CYAN}--- Delete Task ---{Style.RESET_ALL}")

        try:
            task_id = int(input("Enter task ID: ").strip())
            task = self.task_manager.get_task_by_id(task_id)

            if not task:
                print(f"{Fore.RED}Task not found!{Style.RESET_ALL}")
                return

            confirm = input(f"\nAre you sure you want to delete '{task.title}'? (yes/no): ").strip().lower()
            if confirm == 'yes':
                self.task_manager.delete_task(task_id)
                print(f"\n{Fore.GREEN}Task deleted successfully!{Style.RESET_ALL}")
            else:
                print(f"\n{Fore.YELLOW}Deletion cancelled.{Style.RESET_ALL}")

        except ValueError:
            print(f"{Fore.RED}Invalid task ID!{Style.RESET_ALL}")

    def search_tasks(self):
        """Search/filter tasks"""
        print(f"\n{Fore.CYAN}--- Search/Filter Tasks ---{Style.RESET_ALL}")

        keyword = input("Search keyword (optional): ").strip() or None
        category = input("Category (optional): ").strip() or None
        priority = input("Priority (low/medium/high, optional): ").strip().lower() or None
        status = input("Status (pending/in_progress/completed/cancelled, optional): ").strip().lower() or None

        tasks = self.task_manager.search_tasks(
            keyword=keyword,
            category=category,
            priority=priority,
            status=status
        )

        print()
        display_tasks(tasks, show_description=False)

    def export_tasks(self):
        """Export tasks to file"""
        print(f"\n{Fore.CYAN}--- Export Tasks ---{Style.RESET_ALL}")
        print("1. Export as CSV")
        print("2. Export as JSON")

        choice = input("\nChoose format: ").strip()
        tasks = self.task_manager.get_all_tasks()

        if not tasks:
            print(f"{Fore.YELLOW}No tasks to export.{Style.RESET_ALL}")
            return

        filename = input("Enter filename (press Enter for default): ").strip()

        if choice == '1':
            filename = filename or 'tasks_export.csv'
            if not filename.endswith('.csv'):
                filename += '.csv'
            success = export_to_csv(tasks, filename)
        elif choice == '2':
            filename = filename or 'tasks_export.json'
            if not filename.endswith('.json'):
                filename += '.json'
            success = export_to_json(tasks, filename)
        else:
            print(f"{Fore.RED}Invalid choice!{Style.RESET_ALL}")
            return

        if success:
            print(f"\n{Fore.GREEN}Tasks exported to {filename}{Style.RESET_ALL}")
        else:
            print(f"\n{Fore.RED}Export failed.{Style.RESET_ALL}")

    def show_statistics(self):
        """Display task statistics"""
        print(f"\n{Fore.CYAN}--- Task Statistics ---{Style.RESET_ALL}")
        stats = self.task_manager.get_statistics()
        display_statistics(stats)
