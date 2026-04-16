def main():
    my_tasks = []

    while True:
        # INPUT
        print("\nOptions: 1. Add Task | 2. View Tasks | 3. Exit")
        choice = input("Select an option: ")

        # PROCESS
        if choice == '1':
            new_task = input("Enter the task: ")
            my_tasks.append(new_task)
            print(f"Task '{new_task}' successfully stored.")

        elif choice == '2':
            print("\n--- YOUR CURRENT TASKS ---")
            if not my_tasks:
                print("The list is currently empty.")
            else:
                for i, task in enumerate(my_tasks, 1):
                    print(f"{i}. {task}")

        elif choice == '3':
            print("=rogram ended.")
            break

        else:
            print("Invalid choice.1")

# Run program
if __name__ == "__main__":
    main()