"""
Task Management System - Main Application
"""

from task_manager import task_utils  # ← FIX THIS LINE


def print_menu():
    print("\n" + "="*50)
    print("        TASK MANAGEMENT SYSTEM")
    print("="*50)
    print("1. Add Task")
    print("2. Mark Task as Complete")
    print("3. View Pending Tasks")
    print("4. View Progress")
    print("5. Exit")
    print("="*50)


def add_task(tasks):
    print("\n" + "="*50)
    print("        ADD NEW TASK")
    print("="*50)

    title = input("Enter task title: ").strip()
    description = input("Enter task description: ").strip()
    due_date = input("Enter due date (YYYY-MM-DD): ").strip()

    return task_utils.add_task(tasks, title, description, due_date)


def complete_task(tasks):
    print("\n" + "="*50)
    print("        MARK TASK AS COMPLETE")
    print("="*50)

    for i, task in enumerate(tasks):
        status = "✓" if task["completed"] else "○"
        print(f"{i}. {status} {task['title']}")

    try:
        index = int(input("\nEnter task number: "))
        return task_utils.mark_task_as_complete(tasks, index)
    except ValueError:
        return False, "Invalid input.", tasks


def show_pending_tasks(tasks):
    print("\n" + "="*50)
    print("        PENDING TASKS")
    print("="*50)

    pending, message = task_utils.view_pending_tasks(tasks)

    if pending:
        for i, task in enumerate(pending):
            print(f"{i}. {task['title']} - Due: {task['due_date']}")
    else:
        print(f"\n{message}")


def show_progress(tasks):
    print("\n" + "="*50)
    print("        PROGRESS REPORT")
    print("="*50)

    total, completed, pending, percent = task_utils.calculate_progress(tasks)
    print(f"Total Tasks: {total}")
    print(f"Completed Tasks: {completed}")
    print(f"Pending Tasks: {pending}")
    print(f"Completion: {percent:.1f}%")


def main():
    tasks = []

    while True:
        print_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            _, message, tasks = add_task(tasks)
            print(f"\n{message}")
        elif choice == "2":
            if not tasks:
                print("\nNo tasks available.")
            else:
                _, message, tasks = complete_task(tasks)
                print(f"\n{message}")
        elif choice == "3":
            show_pending_tasks(tasks)
        elif choice == "4":
            show_progress(tasks)
        elif choice == "5":
            print("\nGoodbye!")
            break
        else:
            print("\nInvalid choice.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()