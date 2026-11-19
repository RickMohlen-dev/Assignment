import os
import json
import uuid
tasks = []

while True:
    os.system("cls")

    print("=================")
    print("TASK MANAGER")
    print("=================")
    print("1. Add task")
    print("2. List tasks")
    print("3. Complete task")
    print("4. Delete task")
    print("5. Save tasks")
    print("6. Load tasks")
    print("7. Exit")
    choice = input("\nChoose an option: ")

    pause = True

    if choice == "1":
        title = input("\nEnter task title: ")

        task = {
            "id": str(uuid.uuid4()),
            "title": title,
            "completed": False
        }

        tasks.append(task)
        print("\nTask added successfully!")

    elif choice == "2":
        if len(tasks) == 0:
            print("\nNo tasks found.")
        else:
            print("\n=================")
            print("YOUR TASKS")
            print("=================")

            for number, task in enumerate(tasks, start=1):
                status = "[X]" if task["completed"] else "[ ]"
                print(f"{number}. {status} {task['title']}")

    elif choice == "3":
        if len(tasks) == 0:
            print("\nNo tasks to complete.")
        else:
            print("\nYOUR TASKS")

            for number, task in enumerate(tasks, start=1):
                status = "[X]" if task["completed"] else "[ ]"
                print(f"{number}. {status} {task['title']}")

            try:
                task_number = int(input("\nEnter task number to complete: "))

                if 1 <= task_number <= len(tasks):
                    tasks[task_number - 1]["completed"] = True
                    print("\nTask completed!")
                else:
                    print("\nInvalid task number.")

            except ValueError:
                print("\nPlease enter a valid number.")

    elif choice == "4":
        if len(tasks) == 0:
            print("\nNo tasks to delete.")
            print("0. Go back to menu")

            input("\nPress 0 to go back: ")
            pause = False

        else:
            print("\nYOUR TASKS")

            for number, task in enumerate(tasks, start=1):
                print(f"{number}. {task['title']}")

            try:
                task_number = int(input("\nEnter task number to delete: "))

                if 1 <= task_number <= len(tasks):
                    tasks.pop(task_number - 1)
                    print("\nTask deleted successfully!")
                else:
                    print("\nInvalid task number.")

            except ValueError:
                print("\nPlease enter a valid number.")

    elif choice == "5":
        with open("tasks.json", "w") as file:
            json.dump(tasks, file, indent=4)

        print("\nTasks saved successfully!")

    elif choice == "6":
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
                    try:
                        uuid.UUID(task["id"])
                    except (ValueError, TypeError, AttributeError):
                        raise ValueError("Invalid task ID")
            tasks = loaded_tasks

            print("\nTasks loaded successfully!")

        except FileNotFoundError:
            print("\nNo saved tasks found.")

        except json.JSONDecodeError:
            print("\nError: tasks.json contains invalid data.")

        except ValueError:
            print("\nError: Invalid task data.")

    elif choice == "7":
        print("\nGoodbye!")
        break

    else:
        print("\nInvalid option.")

    if pause:
        input("\nPress Enter to return to menu...")
