from datetime import datetime


def validate_task_title(title):
    if not isinstance(title, str):
        raise ValueError("Error: Task title must be a string.")
    if len(title) == 0 or len(title.strip()) == 0:
        raise ValueError("Error: Task title cannot be empty.")
    return True


def validate_task_description(description):
    if not isinstance(description, str):
        raise ValueError("Error: Task description must be a string.")
    if len(description) == 0 or len(description.strip()) == 0:
        raise ValueError("Error: Task description cannot be empty.")
    return True


def validate_due_date(due_date):
    if not isinstance(due_date, str):
        raise ValueError("Error: Due date must be a string.")
    if len(due_date) == 0 or len(due_date.strip()) == 0:
        raise ValueError("Error: Due date cannot be empty.")
    try:
        datetime.strptime(due_date.strip(), "%Y-%m-%d")
        return True
    except ValueError:
        raise ValueError("Error: Invalid due date format. Please use YYYY-MM-DD.")
