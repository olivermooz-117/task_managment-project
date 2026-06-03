"""
Task utility functions for managing tasks.
"""

from datetime import datetime


def validate_task_title(title):
    if not isinstance(title, str) or not title.strip():
        return False, "Title cannot be empty."
    return True, ""


def validate_task_description(description):
    if not isinstance(description, str) or not description.strip():
        return False, "Description cannot be empty."
    return True, ""


def validate_due_date(due_date):
    if not isinstance(due_date, str) or not due_date.strip():
        return False, "Due date cannot be empty."

    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        return False, "Due date must be in YYYY-MM-DD format."

    return True, ""


def add_task(tasks_list, title, description, due_date):
    """
    Add a new task to the tasks list after validation.
    
    Args:
        tasks_list (list): Current list of tasks
        title (str): Task title
        description (str): Task description
        due_date (str): Task due date
    
    Returns:
        tuple: (success, message, updated_tasks_list)
    """
    # Validate input data
    is_valid_title, title_msg = validate_task_title(title)
    is_valid_desc, desc_msg = validate_task_description(description)
    is_valid_date, date_msg = validate_due_date(due_date)
    
    if not is_valid_title:
        return False, title_msg, tasks_list
    if not is_valid_desc:
        return False, desc_msg, tasks_list
    if not is_valid_date:
        return False, date_msg, tasks_list
    
    # Create task dictionary
    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date,
        "completed": False
    }
    
    # Add to tasks list
    tasks_list.append(task)
    
    return True, f"Task '{title}' added successfully!", tasks_list


def mark_task_as_complete(tasks_list, task_index):
    """
    Mark a task as complete by its index.
    
    Args:
        tasks_list (list): Current list of tasks
        task_index (int): Index of task to mark as complete
    
    Returns:
        tuple: (success, message, updated_tasks_list)
    """
    if not tasks_list:
        return False, "No tasks available to mark as complete.", tasks_list
    
    if task_index < 0 or task_index >= len(tasks_list):
        return False, f"Invalid task index. Please enter a number between 0 and {len(tasks_list) - 1}.", tasks_list
    
    task = tasks_list[task_index]
    
    if task["completed"]:
        return False, f"Task '{task['title']}' is already marked as complete.", tasks_list
    
    task["completed"] = True
    return True, f"Task '{task['title']}' marked as complete!", tasks_list


def view_pending_tasks(tasks_list):
    """
    View all pending (incomplete) tasks.
    
    Args:
        tasks_list (list): Current list of tasks
    
    Returns:
        tuple: (pending_tasks_list, message)
    """
    pending_tasks = [task for task in tasks_list if not task["completed"]]
    
    if not pending_tasks:
        return pending_tasks, "No pending tasks found. Great job!"
    
    return pending_tasks, f"Found {len(pending_tasks)} pending task(s)."


def calculate_progress(tasks_list):
    """
    Calculate task completion progress.
    
    Args:
        tasks_list (list): Current list of tasks
    
    Returns:
        tuple: (total_tasks, completed_tasks, pending_tasks, completion_percentage)
    """
    total_tasks = len(tasks_list)
    
    if total_tasks == 0:
        return 0, 0, 0, 0.0
    
    completed_tasks = sum(1 for task in tasks_list if task["completed"])
    pending_tasks = total_tasks - completed_tasks
    completion_percentage = (completed_tasks / total_tasks) * 100
    
    return total_tasks, completed_tasks, pending_tasks, completion_percentage