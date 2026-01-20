"""Utility functions for export and display"""

import csv
import json
from datetime import datetime
from tabulate import tabulate
from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)


def export_to_csv(tasks, filename='tasks_export.csv'):
    """Export tasks to CSV file"""
    if not tasks:
        return False

    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['ID', 'Title', 'Description', 'Category', 'Priority',
                      'Due Date', 'Status', 'Created At', 'Updated At']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()
        for task in tasks:
            writer.writerow({
                'ID': task.id,
                'Title': task.title,
                'Description': task.description,
                'Category': task.category,
                'Priority': task.priority,
                'Due Date': task.due_date or '',
                'Status': task.status,
                'Created At': task.created_at,
                'Updated At': task.updated_at
            })

    return True


def export_to_json(tasks, filename='tasks_export.json'):
    """Export tasks to JSON file"""
    if not tasks:
        return False

    tasks_data = []
    for task in tasks:
        tasks_data.append({
            'id': task.id,
            'title': task.title,
            'description': task.description,
            'category': task.category,
            'priority': task.priority,
            'due_date': task.due_date,
            'status': task.status,
            'created_at': task.created_at,
            'updated_at': task.updated_at
        })

    with open(filename, 'w', encoding='utf-8') as jsonfile:
        json.dump(tasks_data, jsonfile, indent=2, ensure_ascii=False)

    return True


def display_tasks(tasks, show_description=True):
    """Display tasks in a formatted table"""
    if not tasks:
        print(f"{Fore.YELLOW}No tasks found.{Style.RESET_ALL}")
        return

    table_data = []
    for task in tasks:
        priority_color = get_priority_color(task.priority)
        status_color = get_status_color(task.status)

        row = [
            task.id,
            task.title[:40] + '...' if len(task.title) > 40 else task.title,
            task.category or '-',
            f"{priority_color}{task.priority}{Style.RESET_ALL}",
            f"{status_color}{task.status}{Style.RESET_ALL}",
            task.due_date or '-'
        ]

        if show_description and task.description:
            row.insert(2, task.description[:30] + '...' if len(task.description) > 30 else task.description)

        table_data.append(row)

    headers = ['ID', 'Title', 'Category', 'Priority', 'Status', 'Due Date']
    if show_description:
        headers.insert(2, 'Description')

    print(tabulate(table_data, headers=headers, tablefmt='grid'))


def display_task_details(task):
    """Display detailed information about a single task"""
    if not task:
        print(f"{Fore.RED}Task not found.{Style.RESET_ALL}")
        return

    priority_color = get_priority_color(task.priority)
    status_color = get_status_color(task.status)

    print(f"\n{Fore.CYAN}{'='*50}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}Task Details{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*50}{Style.RESET_ALL}")
    print(f"ID:          {task.id}")
    print(f"Title:       {task.title}")
    print(f"Description: {task.description or '-'}")
    print(f"Category:    {task.category or '-'}")
    print(f"Priority:    {priority_color}{task.priority}{Style.RESET_ALL}")
    print(f"Status:      {status_color}{task.status}{Style.RESET_ALL}")
    print(f"Due Date:    {task.due_date or '-'}")
    print(f"Created:     {task.created_at}")
    print(f"Updated:     {task.updated_at}")
    print(f"{Fore.CYAN}{'='*50}{Style.RESET_ALL}\n")


def display_statistics(stats):
    """Display task statistics in a formatted way"""
    print(f"\n{Fore.CYAN}{'='*50}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}Task Statistics{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*50}{Style.RESET_ALL}\n")

    print(f"{Fore.GREEN}Total Tasks: {stats['total']}{Style.RESET_ALL}")

    if stats.get('overdue', 0) > 0:
        print(f"{Fore.RED}Overdue Tasks: {stats['overdue']}{Style.RESET_ALL}")

    # Status breakdown
    print(f"\n{Fore.YELLOW}By Status:{Style.RESET_ALL}")
    for status, count in stats.get('by_status', {}).items():
        status_color = get_status_color(status)
        print(f"  {status_color}{status.capitalize()}: {count}{Style.RESET_ALL}")

    # Priority breakdown
    print(f"\n{Fore.YELLOW}By Priority:{Style.RESET_ALL}")
    for priority, count in stats.get('by_priority', {}).items():
        priority_color = get_priority_color(priority)
        print(f"  {priority_color}{priority.capitalize()}: {count}{Style.RESET_ALL}")

    # Category breakdown
    if stats.get('by_category'):
        print(f"\n{Fore.YELLOW}By Category:{Style.RESET_ALL}")
        for category, count in stats.get('by_category', {}).items():
            print(f"  {category}: {count}")

    print(f"\n{Fore.CYAN}{'='*50}{Style.RESET_ALL}\n")


def get_priority_color(priority):
    """Get color code for priority"""
    colors = {
        'high': Fore.RED,
        'medium': Fore.YELLOW,
        'low': Fore.GREEN
    }
    return colors.get(priority.lower(), Fore.WHITE)


def get_status_color(status):
    """Get color code for status"""
    colors = {
        'pending': Fore.YELLOW,
        'in_progress': Fore.CYAN,
        'completed': Fore.GREEN,
        'cancelled': Fore.RED
    }
    return colors.get(status.lower(), Fore.WHITE)


def validate_date(date_string):
    """Validate date format (YYYY-MM-DD)"""
    try:
        datetime.strptime(date_string, '%Y-%m-%d')
        return True
    except ValueError:
        return False


def validate_priority(priority):
    """Validate priority value"""
    return priority.lower() in ['low', 'medium', 'high']


def validate_status(status):
    """Validate status value"""
    return status.lower() in ['pending', 'in_progress', 'completed', 'cancelled']
