from datetime import datetime

def validate_task_title(title):
    if not title or not title.strip():
        return False, "Task title cannot be empty."
    return True, "Valid title."

def validate_task_description(description):
    if not description or not description.strip():
        return False, "Task description cannot be empty."
    return True, "Valid description."

def validate_due_date(due_date):
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True, "Valid due date."
    except ValueError:
        return False, "Invalid due date. Use YYYY-MM-DD format."
