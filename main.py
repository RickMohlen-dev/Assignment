print("=================")
print("TASK MANAGER")
print("=================")

while True:
    print("1. Add task")
    print("2. List tasks")
    print("3. Complete task")
    print("4. Delete task")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        print("Add task")
    elif choice == "2":
        print("List tasks")
    elif choice == "3":
        print("Complete task")
    elif choice == "4":
        print("Delete task")
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid option")