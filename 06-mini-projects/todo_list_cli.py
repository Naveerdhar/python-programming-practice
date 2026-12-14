"""
To-Do List (CLI, in-memory)
Add/list/remove tasks in a simple menu loop; data lives only while running.
Example: Demo input adds a task, lists it, exits
Author: Naveerdhar Karri (Python programming practice, beginner level)
"""

tasks = []

while True:
    print("\n1. Add task  2. List tasks  3. Remove task  4. Exit")
    choice = input("Enter choice: ").strip()
    if choice == "1":
        task = input("Enter task: ").strip()
        if task:
            tasks.append(task)
            print("Added:", task)
    elif choice == "2":
        if not tasks:
            print("No tasks.")
        for i, task in enumerate(tasks, start=1):
            print(i, ".", task)
    elif choice == "3":
        if tasks:
            index = int(input("Enter task number to remove: ")) - 1
            if 0 <= index < len(tasks):
                print("Removed:", tasks.pop(index))
            else:
                print("Invalid task number.")
        else:
            print("No tasks to remove.")
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")
