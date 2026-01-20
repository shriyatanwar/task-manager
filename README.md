# Task Manager CLI

A powerful command-line task manager built with Python and SQLite. Manage your tasks efficiently with both interactive menu and direct command-line interfaces.

## Features

- **Add, Edit, Delete Tasks** - Full CRUD operations
- **Task Attributes** - Title, description, category, priority, due date, status
- **Search & Filter** - Find tasks by keyword, category, priority, or status
- **Export Data** - Export tasks to CSV or JSON format
- **Statistics Dashboard** - View task analytics and insights
- **Dual Interface** - Use interactive menu or direct CLI commands
- **Color-coded Output** - Easy-to-read colored terminal output
- **SQLite Database** - Persistent local storage

## Installation

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd taskManager_python
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

## Usage

### Interactive Mode

Run without arguments to start the interactive menu:

```bash
python main.py
```

You'll see a menu with options:
```
=================================================
              TASK MANAGER
=================================================
1. Add New Task
2. List All Tasks
3. View Task Details
4. Update Task
5. Mark Task as Complete
6. Delete Task
7. Search/Filter Tasks
8. Export Tasks
9. View Statistics
0. Exit
=================================================
```

### Command-Line Mode

Use direct commands for quick operations:

#### Add a Task
```bash
python main.py add "Buy groceries" --priority high --category shopping --due 2026-01-25
python main.py add "Finish project report" -d "Complete the Q1 analysis" -p medium -c work
```

#### List Tasks
```bash
# List all tasks
python main.py list

# Filter by status
python main.py list --status pending

# Filter by category
python main.py list --category work

# Filter by priority
python main.py list --priority high
```

#### View Task Details
```bash
python main.py view 5
```

#### Update a Task
```bash
python main.py update 5 --status in_progress
python main.py update 5 --title "Updated title" --priority low
python main.py update 5 -d "New description" -c personal --due 2026-02-01
```

#### Mark Task as Complete
```bash
python main.py complete 5
```

#### Delete a Task
```bash
python main.py delete 5
```

#### Search Tasks
```bash
python main.py search "grocery"
```

#### Export Tasks
```bash
# Export to CSV
python main.py export csv -o my_tasks.csv

# Export to JSON
python main.py export json -o my_tasks.json
```

#### View Statistics
```bash
python main.py stats
```

#### List Categories
```bash
python main.py categories
```

## Task Attributes

- **Title** - Brief task description (required)
- **Description** - Detailed information about the task
- **Category** - Group tasks (e.g., work, personal, shopping)
- **Priority** - low, medium, or high
- **Status** - pending, in_progress, completed, or cancelled
- **Due Date** - Format: YYYY-MM-DD

## Examples

```bash
# Add a high-priority work task
python main.py add "Prepare presentation" -d "Q1 results for team meeting" -c work -p high --due 2026-01-22

# List all pending tasks
python main.py list --status pending

# Update task priority
python main.py update 3 --priority low

# Search for tasks containing "meeting"
python main.py search "meeting"

# Mark task as complete
python main.py complete 3

# Export all tasks to CSV
python main.py export csv

# View statistics
python main.py stats
```

## Project Structure

```
taskManager_python/
├── task_manager/
│   ├── __init__.py         # Package initialization
│   ├── database.py         # SQLite database operations
│   ├── models.py           # Task model and TaskManager class
│   ├── cli.py              # Command-line interface
│   ├── interactive.py      # Interactive menu system
│   └── utils.py            # Utility functions (export, display)
├── main.py                 # Application entry point
├── requirements.txt        # Python dependencies
├── README.md              # Documentation
└── tasks.db               # SQLite database (created on first run)
```

## Technologies Used

- **Python 3.x**
- **SQLite3** - Database
- **argparse** - CLI argument parsing
- **tabulate** - Table formatting
- **colorama** - Terminal colors
- **csv/json** - Data export

## Database Schema

### Tasks Table
- `id` - Primary key (auto-increment)
- `title` - Task title (required)
- `description` - Detailed description
- `category` - Task category
- `priority` - low/medium/high (default: medium)
- `due_date` - Due date (YYYY-MM-DD)
- `status` - pending/in_progress/completed/cancelled
- `created_at` - Timestamp of creation
- `updated_at` - Timestamp of last update

### Categories Table
- `id` - Primary key (auto-increment)
- `name` - Unique category name

## Future Enhancements

- Task reminders/notifications
- Recurring tasks
- Task dependencies
- Tags support
- Time tracking
- Multiple databases/workspaces
- Cloud sync
- Web interface

## Contributing

Feel free to fork this project and submit pull requests for any improvements!

## License

MIT License - Feel free to use this project for learning and personal use.

## Author

Built as an intermediate Python project demonstrating:
- CLI application development
- Database operations with SQLite
- Argument parsing and user input handling
- Data export and visualization
- Clean code architecture and modularity
