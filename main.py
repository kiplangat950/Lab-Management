from task_manager.task_utils import (
    add_task,
    mark_task_as_complete,
    view_pending_tasks,
    calculate_progress,
    tasks,
)


def main():
    while True:
        print("\n--- Task Management System ---")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            title = input("Enter task title: ")
            description = input("Enter task description: ")
            due_date = input("Enter due date (YYYY-MM-DD): ")
            add_task(title, description, due_date)

        elif choice == "2":
            if not tasks:
                print("No tasks available to mark as complete.")
                continue

            print("\nAll Tasks:")
            for i, task in enumerate(tasks, start=1):
                status = "Done" if task["completed"] else "Pending"
                print(f"{i}. {task['title']} [{status}]")

            try:
                task_num = int(input("Enter the task number to mark as complete: "))
                mark_task_as_complete(task_num - 1)
            except ValueError:
                print("Error: Please enter a valid number.")

        elif choice == "3":
            view_pending_tasks()

        elif choice == "4":
            progress = calculate_progress()
            print(f"Task Completion Progress: {progress:.2f}%")

        elif choice == "5":
            print("Exiting Task Management System. Goodbye!")
            break

        else:
            print("Invalid choice. Please select a number between 1 and 5.")


if __name__ == "__main__":
    main()
