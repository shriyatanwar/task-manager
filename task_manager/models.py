"""Task model and operations"""

from datetime import datetime
from task_manager.database import Database


class Task:
    def __init__(self, title, description='', category='', priority='medium',
                 due_date=None, status='pending', task_id=None, created_at=None, updated_at=None):
        self.id = task_id
        self.title = title
        self.description = description
        self.category = category
        self.priority = priority
        self.due_date = due_date
        self.status = status
        self.created_at = created_at
        self.updated_at = updated_at

    def __repr__(self):
        return f"Task({self.id}, {self.title}, {self.priority}, {self.status})"


class TaskManager:
    def __init__(self, db_path='tasks.db'):
        self.db = Database(db_path)

    def add_task(self, title, description='', category='', priority='medium', due_date=None):
        """Add a new task"""
        query = '''
            INSERT INTO tasks (title, description, category, priority, due_date, status)
            VALUES (?, ?, ?, ?, ?, 'pending')
        '''
        task_id = self.db.execute_insert(query, (title, description, category, priority, due_date))

        # Add category if it doesn't exist
        if category:
            self._add_category(category)

        return task_id

    def _add_category(self, category):
        """Add category to categories table if it doesn't exist"""
        query = 'INSERT OR IGNORE INTO categories (name) VALUES (?)'
        self.db.execute_query(query, (category,))

    def get_all_tasks(self, status_filter=None):
        """Get all tasks, optionally filtered by status"""
        if status_filter:
            query = 'SELECT * FROM tasks WHERE status = ? ORDER BY created_at DESC'
            results = self.db.execute_query(query, (status_filter,))
        else:
            query = 'SELECT * FROM tasks ORDER BY created_at DESC'
            results = self.db.execute_query(query)

        return self._parse_tasks(results)

    def get_task_by_id(self, task_id):
        """Get a specific task by ID"""
        query = 'SELECT * FROM tasks WHERE id = ?'
        results = self.db.execute_query(query, (task_id,))

        if results:
            return self._parse_tasks(results)[0]
        return None

    def update_task(self, task_id, **kwargs):
        """Update task fields"""
        allowed_fields = ['title', 'description', 'category', 'priority', 'due_date', 'status']
        update_fields = []
        values = []

        for key, value in kwargs.items():
            if key in allowed_fields and value is not None:
                update_fields.append(f"{key} = ?")
                values.append(value)

        if not update_fields:
            return False

        # Add updated_at timestamp
        update_fields.append("updated_at = CURRENT_TIMESTAMP")
        values.append(task_id)

        query = f"UPDATE tasks SET {', '.join(update_fields)} WHERE id = ?"
        self.db.execute_query(query, values)

        # Update category if provided
        if 'category' in kwargs and kwargs['category']:
            self._add_category(kwargs['category'])

        return True

    def delete_task(self, task_id):
        """Delete a task"""
        query = 'DELETE FROM tasks WHERE id = ?'
        self.db.execute_query(query, (task_id,))
        return True

    def search_tasks(self, keyword=None, category=None, priority=None, status=None):
        """Search tasks by various criteria"""
        query = 'SELECT * FROM tasks WHERE 1=1'
        params = []

        if keyword:
            query += ' AND (title LIKE ? OR description LIKE ?)'
            params.extend([f'%{keyword}%', f'%{keyword}%'])

        if category:
            query += ' AND category = ?'
            params.append(category)

        if priority:
            query += ' AND priority = ?'
            params.append(priority)

        if status:
            query += ' AND status = ?'
            params.append(status)

        query += ' ORDER BY created_at DESC'
        results = self.db.execute_query(query, params if params else None)

        return self._parse_tasks(results)

    def get_all_categories(self):
        """Get all unique categories"""
        query = 'SELECT name FROM categories ORDER BY name'
        results = self.db.execute_query(query)
        return [row[0] for row in results]

    def get_statistics(self):
        """Get task statistics"""
        stats = {}

        # Total tasks
        query = 'SELECT COUNT(*) FROM tasks'
        stats['total'] = self.db.execute_query(query)[0][0]

        # Tasks by status
        query = 'SELECT status, COUNT(*) FROM tasks GROUP BY status'
        results = self.db.execute_query(query)
        stats['by_status'] = {row[0]: row[1] for row in results}

        # Tasks by priority
        query = 'SELECT priority, COUNT(*) FROM tasks GROUP BY priority'
        results = self.db.execute_query(query)
        stats['by_priority'] = {row[0]: row[1] for row in results}

        # Tasks by category
        query = 'SELECT category, COUNT(*) FROM tasks WHERE category != "" GROUP BY category'
        results = self.db.execute_query(query)
        stats['by_category'] = {row[0]: row[1] for row in results}

        # Overdue tasks
        query = 'SELECT COUNT(*) FROM tasks WHERE due_date < date("now") AND status != "completed"'
        stats['overdue'] = self.db.execute_query(query)[0][0]

        return stats

    def _parse_tasks(self, results):
        """Parse database results into Task objects"""
        tasks = []
        for row in results:
            task = Task(
                task_id=row[0],
                title=row[1],
                description=row[2],
                category=row[3],
                priority=row[4],
                due_date=row[5],
                status=row[6],
                created_at=row[7],
                updated_at=row[8]
            )
            tasks.append(task)
        return tasks
