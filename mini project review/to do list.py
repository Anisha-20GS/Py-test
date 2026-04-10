tasks = []

while True:
    print("\n1. Add task")
    print("2. Remove task")
    print("3. Show tasks")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        t = input("Enter task: ")
        tasks.append(t)
        print("Task added")

    elif choice == "2":
        t = input("Enter task to remove: ")
        if t in tasks:
            tasks.remove(t)
            print("Task removed")
        else:
            print("Task not found")

    elif choice == "3":
        print("Your tasks:")
        for t in tasks:
            print("-", t)

    elif choice == "4":
        break

    else:
        print("Invalid choice")