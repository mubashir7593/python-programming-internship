
# Day 3: Task Manager with JSON Persistence
# Python Programming Internship

import json
import os
from datetime import date

DATA_FILE = "tasks.json"
BACKUP_FILE = "tasks_backup.json"
ID_FILE = "last_task_id.txt"


# 1. Load tasks from JSON file
def load_tasks():
    if not os.path.exists(DATA_FILE):
        print("No existing task file found. Starting fresh.")
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            tasks = json.load(file)

        if not isinstance(tasks, list):
            raise ValueError("Invalid task data format.")

        # Validate task records
        required_keys = {"id", "title", "priority", "done", "created_at"}
        for task in tasks:
            if (
                not isinstance(task, dict)
                or not required_keys.issubset(task)
                or not isinstance(task["id"], int)
                or isinstance(task["id"], bool)
                or not isinstance(task["title"], str)
                or not isinstance(task["priority"], str)
                or task["priority"] not in ("High", "Medium", "Low")
                or not isinstance(task["done"], bool)
                or not isinstance(task["created_at"], str)
            ):
                raise ValueError("Invalid task record.")

        # Check duplicate IDs
        ids = [task["id"] for task in tasks]
        if len(ids) != len(set(ids)) or any(task_id < 1 for task_id in ids):
            raise ValueError("Duplicate or invalid task IDs.")

        return tasks

    except (json.JSONDecodeError, ValueError, TypeError):
        if os.path.exists(BACKUP_FILE):
            print("Warning: Backup file already exists.")
            print("The corrupted file was not overwritten.")
        else:
            try:
                os.replace(DATA_FILE, BACKUP_FILE)
                print(f"Corrupted file backed up as {BACKUP_FILE}.")
            except OSError as error:
                print(f"Backup error: {error}")

        print("Warning: Invalid task data. Starting with empty tasks.")
        return []

    except OSError as error:
        print(f"File error: {error}")
        return []


# 2. Save tasks to JSON file
def save_tasks(tasks):
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4, ensure_ascii=False)

        return True

    except OSError as error:
        print(f"Error saving tasks: {error}")
        return False


# 3. Generate unique task ID
def get_next_id(tasks):
    max_existing = max(
        (task["id"] for task in tasks),
        default=0
    )

    try:
        with open(ID_FILE, "r", encoding="utf-8") as file:
            last_id = int(file.read().strip())
    except (FileNotFoundError, ValueError):
        last_id = 0
    except OSError as error:
        print(f"ID file error: {error}")
        last_id = 0

    return max(max_existing, last_id) + 1


# 4. Add a new task
def add_task(tasks):
    print("\n--- ADD NEW TASK ---")

    title = input("Enter task title: ").strip()

    if not title:
        print("Error: Task title cannot be empty!")
        return

    print("\nSelect Priority:")
    print("1. High")
    print("2. Medium")
    print("3. Low")

    priority_choices = {
        "1": "High",
        "2": "Medium",
        "3": "Low"
    }

    choice = input("Enter choice (1-3): ").strip()

    if choice not in priority_choices:
        print("Error: Invalid priority choice!")
        return

    next_id = get_next_id(tasks)

    new_task = {
        "id": next_id,
        "title": title,
        "priority": priority_choices[choice],
        "done": False,
        "created_at": date.today().isoformat()
    }

    tasks.append(new_task)

    if save_tasks(tasks):
        try:
            with open(ID_FILE, "w", encoding="utf-8") as file:
                file.write(str(next_id))

            print(f"Success: Task added with ID {next_id}!")

        except OSError as error:
            tasks.pop()
            save_tasks(tasks)
            print(f"Error saving task ID: {error}")


# 5. List tasks - pending first, priority sorted
def list_tasks(tasks):
    print("\n--- TASK LIST ---")

    if not tasks:
        print("No tasks available.")
        return

    priority_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    sorted_tasks = sorted(
        tasks,
        key=lambda task: (
            task["done"],
            priority_order[task["priority"]],
            task["id"]
        )
    )

    for task in sorted_tasks:
        status = "Done" if task["done"] else "Pending"

        print(
            f"ID: {task['id']} | "
            f"Title: {task['title']} | "
            f"Priority: {task['priority']} | "
            f"Status: {status} | "
            f"Created: {task['created_at']}"
        )


# 6. Mark task as done
def mark_done(tasks):
    print("\n--- MARK TASK DONE ---")

    try:
        task_id = int(input("Enter task ID: "))
        if task_id < 1:
            raise ValueError
    except ValueError:
        print("Error: Please enter a valid positive numeric ID!")
        return

    for task in tasks:
        if task["id"] == task_id:
            if task["done"]:
                print("This task is already completed.")
                return

            task["done"] = True

            if save_tasks(tasks):
                print(f"Success: Task {task_id} marked as done!")
            else:
                task["done"] = False
            return

    print(f"Error: Task ID {task_id} not found!")


# 7. Delete task by ID
def delete_task(tasks):
    print("\n--- DELETE TASK ---")

    try:
        task_id = int(input("Enter task ID: "))
        if task_id < 1:
            raise ValueError
    except ValueError:
        print("Error: Please enter a valid positive numeric ID!")
        return

    for index, task in enumerate(tasks):
        if task["id"] == task_id:
            deleted_task = tasks.pop(index)

            if save_tasks(tasks):
                print(f"Success: Task {task_id} deleted!")
            else:
                tasks.insert(index, deleted_task)
            return

    print(f"Error: Task ID {task_id} not found!")


# 8. Main menu
def main():
    tasks = load_tasks()

    while True:
        print("\n" + "=" * 40)
        print("       PERSONAL TASK MANAGER")
        print("=" * 40)

        print("1. Add Task")
        print("2. List Tasks")
        print("3. Mark Task Done")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ").strip()

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            list_tasks(tasks)

        elif choice == "3":
            mark_done(tasks)

        elif choice == "4":
            delete_task(tasks)

        elif choice == "5":
            print("\nTasks saved. Goodbye!")
            break

        else:
            print("Invalid choice! Please select 1-5.")


if __name__ == "__main__":
    main()
