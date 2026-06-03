from datetime import datetime
from .validation import validate_task_title, validate_task_description, validate_due_date


def add_task(tasks, title, description, due_date):
    success, message = validate_task_title(title)
    if not success:
        return False, message, tasks

    success, message = validate_task_description(description)
    if not success:
        return False, message, tasks

    success, message = validate_due_date(due_date)
    if not success:
        return False, message, tasks

    new_task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date.strip(),
        "completed": False,
    }
    tasks.append(new_task)
    return True, "Task added successfully!", tasks


def mark_task_as_complete(tasks, index):
    if not tasks:
        return False, "No tasks available to mark as complete.", tasks

    if index < 0 or index >= len(tasks):
        return False, "Invalid task number.", tasks

    tasks[index]["completed"] = True
    return True, "Task marked as complete!", tasks


def view_pending_tasks(tasks):
    pending = [task for task in tasks if not task["completed"]]

    if not pending:
        return [], "No pending tasks. Great job!"

    return pending, f"{len(pending)} pending task(s) found."


def calculate_progress(tasks):
    total = len(tasks)

    if total == 0:
        return 0, 0, 0, 0.0

    completed = sum(1 for task in tasks if task["completed"])
    pending = total - completed
    percentage = (completed / total) * 100

    return total, completed, pending, percentage
