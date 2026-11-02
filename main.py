print("=================")
print("TASK MANAGER")
print("=================")

tasks = []

while True:
    print("\n1. Add task")
    print("2. List tasks")
    print("3. Complete task")
    print("4. Delete task")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        title = input("Enter task title: ")

        task = {
            "title": title,
            "completed": False
        }

        tasks.append(task)

        print("Task added successfully!")

    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks found.")
        else:
            print("=================")
            print("YOUR TASKS")
            print("=================")

            for number, task in enumerate(tasks, start=1):
                status = "[X]" if task["completed"] else "[ ]"
                print(f"{number}. {status} {task['title']}")

    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks to complete.")
        else:
            for number, task in enumerate(tasks, start=1):
                print(f"{number}. {task['title']}")

            task_number = int(input("Enter task number to complete: "))

            if 1 <= task_number <= len(tasks):
                tasks[task_number - 1]["completed"] = True
                print("Task completed!")
            else:
                print("Invalid task number.")

    elif choice == "4":
        print("Delete task")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid option")