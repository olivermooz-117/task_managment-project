"""
Task Management System - Main Application
A menu-based interface for managing tasks.
"""

from project_foldedef import task_utils


def display_header(title):
    print("\n" + "=" * 50)
    print(f"        {title}")
    print("=" * 50)


def display_menu():
    display_header("TASK MANAGEMENT SYSTEM")
    print("1. Add Task")
    print("2. Mark Task as Complete")
    print("3. View Pending Tasks")
    print("4. View Progress")
    print("5. Exit")
    print("=" * 50)


def add_task(tasks):
    display_header("ADD NEW TASK")
    title = input("Enter task title: ").strip()
    description = input("Enter task description: ").strip()
    due_date = input("Enter due date (YYYY-MM-DD): ").strip()
    _, message, tasks = task_utils.add_task(tasks, title, description, due_date)
    print(f"\n{message}")
    return tasks


def mark_task_complete(tasks):
    if not tasks:
        print("\nNo tasks available to mark as complete.")
        return tasks

    display_header("MARK TASK AS COMPLETE")
    for i, task in enumerate(tasks):
        status = "✓" if task["completed"] else "○"
        print(f"{i}. {status} {task['title']} - Due: {task['due_date']}")

    try:
        index = int(input("\nEnter task number to mark as complete: "))
        _, message, tasks = task_utils.mark_task_as_complete(tasks, index)
        print(f"\n{message}")
    except ValueError:
        print("\nInvalid input. Please enter a number.")

    return tasks


def view_pending(tasks):
    display_header("PENDING TASKS")
    pending_tasks, message = task_utils.view_pending_tasks(tasks)

    if pending_tasks:
        for i, task in enumerate(pending_tasks):
            print(f"\n{i}. Title: {task['title']}")
            print(f"   Description: {task['description']}")
            print(f"   Due Date: {task['due_date']}")
            print("-" * 40)
    else:
        print(f"\n{message}")


def view_progress(tasks):
    display_header("PROGRESS REPORT")
    total, completed, pending, percentage = task_utils.calculate_progress(tasks)

    print(f"Total Tasks:     {total}")
    print(f"Completed Tasks: {completed}")
    print(f"Pending Tasks:   {pending}")
    print(f"Completion:      {percentage:.1f}%")

    if total > 0:
        bar_length = 30
        filled = int(bar_length * percentage / 100)
        bar = "█" * filled + "░" * (bar_length - filled)
        print(f"\nProgress: [{bar}] {percentage:.1f}%")


def main():
    """Main program loop."""
    tasks = []

    while True:
        display_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            tasks = add_task(tasks)
        elif choice == "2":
            tasks = mark_task_complete(tasks)
        elif choice == "3":
            view_pending(tasks)
        elif choice == "4":
            view_progress(tasks)
        elif choice == "5":
            display_header("Thank you for using Task Management System!")
            print("  Goodbye!")
            break
        else:
            print("\nInvalid choice. Please enter 1, 2, 3, 4, or 5.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()