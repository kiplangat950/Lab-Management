from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date,
)

tasks = []


def add_task(title, description, due_date):
    try:
        validate_task_title(title)
        validate_task_description(description)
        validate_due_date(due_date)
    except ValueError as e:
        print(e)
        return False

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date.strip(),
        "completed": False,
    }
    tasks.append(task)
    print("Task added successfully!")
    return True


def mark_task_as_complete(index, tasks=tasks):
    if index < 0 or index >= len(tasks):
        print("Error: Invalid task number.")
        return False
    tasks[index]["completed"] = True
    print("Task marked as complete!")
    return True


def view_pending_tasks(tasks=tasks):
    pending = [(i, task) for i, task in enumerate(tasks) if not task["completed"]]
    if not pending:
        print("No pending tasks.")
        return []

    print("\nPending Tasks:")
    for idx, task in pending:
        print(f"{idx + 1}. {task['title']} (Due: {task['due_date']}) - {task['description']}")
    return [task for _, task in pending]


def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        return 0.0
    completed_count = sum(1 for task in tasks if task["completed"])
    progress = (completed_count / len(tasks)) * 100
    return progress
