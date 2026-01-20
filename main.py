#!/usr/bin/env python3
"""
Task Manager CLI Application
A command-line tool for managing tasks with SQLite database
"""

import sys
from task_manager.cli import create_parser, handle_cli_command
from task_manager.interactive import InteractiveMenu
from task_manager.models import TaskManager
from colorama import Fore, Style


def main():
    """Main entry point for the application"""
    parser = create_parser()
    args = parser.parse_args()

    # Initialize task manager
    task_manager = TaskManager()

    # If no command is provided, run in interactive mode
    if args.command is None:
        print(f"\n{Fore.GREEN}Starting Task Manager in Interactive Mode...{Style.RESET_ALL}")
        menu = InteractiveMenu()
        menu.run()
    else:
        # Run in CLI command mode
        try:
            handle_cli_command(args, task_manager)
        except Exception as e:
            print(f"{Fore.RED}Error: {str(e)}{Style.RESET_ALL}")
            sys.exit(1)


if __name__ == '__main__':
    main()
