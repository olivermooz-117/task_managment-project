from datetime import datetime

# Import validation functions
from task_manager.validation import validate_task_title, validate_task_description, validate_due_date, validate_priority

# Define tasks list
tasks = []

# Implement add_task function
def add_task(title, description, due_date, priority):
    is_valid, error_message = validate_task_title(title)
    if not is_valid:
        print(error_message)
        return

    is_valid, error_message = validate_task_description(description)
    if not is_valid:
        print(error_message)
        return

    is_valid, error_message = validate_due_date(due_date)
    if not is_valid:
        print(error_message)
        return
    
    is_valid, error_message = validate_priority(priority)
    if not is_valid:
        print(error_message)
        return

    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "priority": priority,
        "status": "pending"
    }
    tasks.append(task)
    print("Task added successfully!")
    
# Implement mark_task_as_complete function
def mark_task_as_complete(index):
    # Convert 1-based input index to 0-based list index
    zero_index = index - 1
    if 0 <= zero_index < len(tasks):
        tasks[zero_index]["status"] = "complete"
        print("Task marked as complete!")
    else:
        print("Invalid task index. Please enter a valid index.")
    
# Implement view_pending_tasks function
def view_pending_tasks():
    pending_tasks = [task for task in tasks if task["status"] == "pending"]
    if not pending_tasks:
        return
    for task in pending_tasks:
        print(f"Title: {task['title']}, Description: {task['description']}, Due Date: {task['due_date']}")

# Implement calculate_progress function
def calculate_progress():
    total_tasks = len(tasks)
    if total_tasks == 0:
        return 0.0
    completed_tasks = len([task for task in tasks if task["status"] == "complete"])
    progress = (completed_tasks / total_tasks * 100)
    return progress