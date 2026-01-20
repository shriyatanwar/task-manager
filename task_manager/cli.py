"""Command-line interface for Task Manager"""

import argparse
from task_manager.models import TaskManager
from task_manager.utils import (
    display_tasks, display_task_details, display_statistics,
    export_to_csv, export_to_json, validate_date, validate_priority, validate_status
)
from colorama import Fore, Style


def create_parser():
    """Create argument parser for CLI"""
    parser = argparse.ArgumentParser(
        description='Task Manager CLI - Manage your tasks efficiently',
        epilog='Run without arguments for interactive mode'
    )

    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Add task
    add_parser = subparsers.add_parser('add', help='Add a new task')
    add_parser.add_argument('title', help='Task title')
    add_parser.add_argument('-d', '--description', default='', help='Task description')
    add_parser.add_argument('-c', '--category', default='', help='Task category')
    add_parser.add_argument('-p', '--priority', default='medium',
                           choices=['low', 'medium', 'high'], help='Task priority')
    add_parser.add_argument('--due', help='Due date (YYYY-MM-DD)')

    # List tasks
    list_parser = subparsers.add_parser('list', help='List all tasks')
    list_parser.add_argument('-s', '--status', help='Filter by status')
    list_parser.add_argument('-c', '--category', help='Filter by category')
    list_parser.add_argument('-p', '--priority', help='Filter by priority')

    # View task
    view_parser = subparsers.add_parser('view', help='View task details')
    view_parser.add_argument('id', type=int, help='Task ID')

    # Update task
    update_parser = subparsers.add_parser('update', help='Update a task')
    update_parser.add_argument('id', type=int, help='Task ID')
    update_parser.add_argument('-t', '--title', help='New title')
    update_parser.add_argument('-d', '--description', help='New description')
    update_parser.add_argument('-c', '--category', help='New category')
    update_parser.add_argument('-p', '--priority', choices=['low', 'medium', 'high'],
                              help='New priority')
    update_parser.add_argument('-s', '--status',
                              choices=['pending', 'in_progress', 'completed', 'cancelled'],
                              help='New status')
    update_parser.add_argument('--due', help='New due date (YYYY-MM-DD)')

    # Complete task
    complete_parser = subparsers.add_parser('complete', help='Mark task as completed')
    complete_parser.add_argument('id', type=int, help='Task ID')

    # Delete task
    delete_parser = subparsers.add_parser('delete', help='Delete a task')
    delete_parser.add_argument('id', type=int, help='Task ID')

    # Search tasks
    search_parser = subparsers.add_parser('search', help='Search tasks')
    search_parser.add_argument('keyword', help='Search keyword')

    # Export tasks
    export_parser = subparsers.add_parser('export', help='Export tasks')
    export_parser.add_argument('format', choices=['csv', 'json'], help='Export format')
    export_parser.add_argument('-o', '--output', help='Output filename')

    # Statistics
    subparsers.add_parser('stats', help='Show task statistics')

    # Categories
    subparsers.add_parser('categories', help='List all categories')

    return parser


def handle_cli_command(args, task_manager):
    """Handle CLI commands"""
    if args.command == 'add':
        # Validate due date if provided
        if args.due and not validate_date(args.due):
            print(f"{Fore.RED}Error: Invalid date format. Use YYYY-MM-DD{Style.RESET_ALL}")
            return

        task_id = task_manager.add_task(
            title=args.title,
            description=args.description,
            category=args.category,
            priority=args.priority,
            due_date=args.due
        )
        print(f"{Fore.GREEN}Task added successfully! ID: {task_id}{Style.RESET_ALL}")

    elif args.command == 'list':
        # Apply filters
        if args.status or args.category or args.priority:
            tasks = task_manager.search_tasks(
                category=args.category,
                priority=args.priority,
                status=args.status
            )
        else:
            tasks = task_manager.get_all_tasks()

        display_tasks(tasks, show_description=False)

    elif args.command == 'view':
        task = task_manager.get_task_by_id(args.id)
        display_task_details(task)

    elif args.command == 'update':
        # Validate inputs
        if args.due and not validate_date(args.due):
            print(f"{Fore.RED}Error: Invalid date format. Use YYYY-MM-DD{Style.RESET_ALL}")
            return

        update_data = {}
        if args.title:
            update_data['title'] = args.title
        if args.description:
            update_data['description'] = args.description
        if args.category:
            update_data['category'] = args.category
        if args.priority:
            update_data['priority'] = args.priority
        if args.status:
            update_data['status'] = args.status
        if args.due:
            update_data['due_date'] = args.due

        if update_data:
            task_manager.update_task(args.id, **update_data)
            print(f"{Fore.GREEN}Task {args.id} updated successfully!{Style.RESET_ALL}")
        else:
            print(f"{Fore.YELLOW}No updates provided.{Style.RESET_ALL}")

    elif args.command == 'complete':
        task_manager.update_task(args.id, status='completed')
        print(f"{Fore.GREEN}Task {args.id} marked as completed!{Style.RESET_ALL}")

    elif args.command == 'delete':
        task_manager.delete_task(args.id)
        print(f"{Fore.GREEN}Task {args.id} deleted successfully!{Style.RESET_ALL}")

    elif args.command == 'search':
        tasks = task_manager.search_tasks(keyword=args.keyword)
        display_tasks(tasks, show_description=False)

    elif args.command == 'export':
        tasks = task_manager.get_all_tasks()
        if not tasks:
            print(f"{Fore.YELLOW}No tasks to export.{Style.RESET_ALL}")
            return

        filename = args.output if args.output else f'tasks_export.{args.format}'

        if args.format == 'csv':
            success = export_to_csv(tasks, filename)
        else:
            success = export_to_json(tasks, filename)

        if success:
            print(f"{Fore.GREEN}Tasks exported to {filename}{Style.RESET_ALL}")
        else:
            print(f"{Fore.RED}Export failed.{Style.RESET_ALL}")

    elif args.command == 'stats':
        stats = task_manager.get_statistics()
        display_statistics(stats)

    elif args.command == 'categories':
        categories = task_manager.get_all_categories()
        if categories:
            print(f"\n{Fore.CYAN}Available Categories:{Style.RESET_ALL}")
            for cat in categories:
                print(f"  - {cat}")
            print()
        else:
            print(f"{Fore.YELLOW}No categories found.{Style.RESET_ALL}")
