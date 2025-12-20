from todo_manager import TodoManager

manager = TodoManager()

while True:
    print("\n--- Todo App ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")

    choice_input = input("Input what you want to do (1-5): ")

    if not choice_input.isdigit():
        print("Please enter a number.")
        continue

    choice = int(choice_input)

    if choice not in [1, 2, 3, 4, 5]:
        print("Please enter a number between 1 and 5.")
        continue

    if choice == 1:
        title = input("Enter your task title: ")
        manager.add_task(title)

    elif choice == 2:
        manager.view_tasks()

    elif choice == 3:
        task_id_input = input("Enter task ID to update: ")
        if not task_id_input.isdigit():
            print("Task ID must be a number.")
            continue

        task_id = int(task_id_input)
        new_title = input("Enter new title (leave blank to keep current): ")
        completed_input = input(
            "Is the task completed? (yes/no/leave blank): "
        ).strip().lower()

        if completed_input == "yes":
            completed = True
        elif completed_input == "no":
            completed = False
        else:
            completed = None

        manager.update_task(task_id, new_title if new_title else None, completed)

    elif choice == 4:
        task_id_input = input("Enter task ID to delete: ")
        if not task_id_input.isdigit():
            print("Task ID must be a number.")
            continue

        task_id = int(task_id_input)
        manager.delete_task(task_id)

    elif choice == 5:
        print("Exiting the Todo App. Goodbye!")
        break


        
        
