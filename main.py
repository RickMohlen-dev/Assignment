import os
import json
import uuid


def save_tasks(tasks):
    try:
        with open("tasks.json", "w") as file:
            json.dump(tasks, file, indent=4)

        print("\nTasks saved successfully!")

    except OSError:
        print("\nError: Could not save tasks.")


def load_tasks():
    try:
        with open("tasks.json", "r") as file:
            loaded_tasks = json.load(file)

        if not isinstance(loaded_tasks, list):
            raise ValueError("Invalid task data")

        for task in loaded_tasks:
            if not isinstance(task, dict):
                raise ValueError("Invalid task data")

            if not isinstance(task.get("title"), str):
                raise ValueError("Invalid task title")

            if not isinstance(task.get("completed"), bool):
                raise ValueError("Invalid task status")

            if "id" not in task:
                task["id"] = str(uuid.uuid4())
            else:
                if not isinstance(task["id"], str):
                    raise ValueError("Invalid task ID")

                uuid.UUID(task["id"])

        return loaded_tasks

    except FileNotFoundError:
        return []

    except (json.JSONDecodeError, ValueError, TypeError, AttributeError):
        print("Error: Invalid task data.")
        return []


def add_task(tasks):
    title = input("\nEnter task title: ")

    task = {
        "id": str(uuid.uuid4()),
        "title": title,
        "completed": False
    }

    tasks.append(task)

    print("\nTask added successfully!")
    save_tasks(tasks)


def list_tasks(tasks):
    if len(tasks) == 0:
        print("\nNo tasks found.")
        return

    print("\n=================")
    print("YOUR TASKS")
    print("=================")

    for number, task in enumerate(tasks, start=1):
        status = "[X]" if task["completed"] else "[ ]"
        print(f"{number}. {status} {task['title']}")


def complete_task(tasks):
    if len(tasks) == 0:
        print("\nNo tasks to complete.")
        return

    list_tasks(tasks)

    try:
        task_number = int(input("\nEnter task number to complete: "))

        if 1 <= task_number <= len(tasks):
            tasks[task_number - 1]["completed"] = True

            print("\nTask completed!")
            save_tasks(tasks)

        else:
            print("\nInvalid task number.")

    except ValueError:
        print("\nPlease enter a valid number.")


def delete_task(tasks):
    if len(tasks) == 0:
        print("\nNo tasks to delete.")
        return

    list_tasks(tasks)

    try:
        task_number = int(input("\nEnter task number to delete: "))

        if 1 <= task_number <= len(tasks):
            tasks.pop(task_number - 1)

            print("\nTask deleted successfully!")
            save_tasks(tasks)

        else:
            print("\nInvalid task number.")

    except ValueError:
        print("\nPlease enter a valid number.")


# Load saved tasks when the application starts
tasks = load_tasks()


while True:
    os.system("cls" if os.name == "nt" else "clear")

    print("=================")
    print("TASK MANAGER")
    print("=================")
    print("1. Add task")
    print("2. List tasks")
    print("3. Complete task")
    print("4. Delete task")
    print("5. Exit")

    choice = input("\nChoose an option: ")

    if choice == "1":
        add_task(tasks)

    elif choice == "2":
        list_tasks(tasks)

    elif choice == "3":
        complete_task(tasks)

    elif choice == "4":
        delete_task(tasks)

    elif choice == "5":
        print("\nGoodbye!")
        break

    else:
        print("\nInvalid option.")

    input("\nPress Enter to return to menu...")
