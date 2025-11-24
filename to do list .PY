def task():


    tasks = []

    print("----- WELCOME TO SIMPLE TASK MANAGER -----")


    while True:
        try:
            total_task = int(input("How many tasks do you want to add first? "))
            break
        except ValueError:
            print("Please type a number only (example: 1, 2, 3).")


    for i in range(1, total_task + 1):
        task_name = input("Enter task " + str(i) + ": ")
        tasks.append(task_name)

    print("\nYour tasks for today are:")
    print(tasks)

    while True:
        print("\nWhat do you want to do now?")
        print("1 - Add a new task")
        print("2 - Update an existing task")
        print("3 - Delete a task")
        print("4 - View all tasks")
        print("5 - Exit the program")

        try:
            operation = int(input("Enter your choice (1-5): "))
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 5.")
            continue


        if operation == 1:
            new_task = input("Enter the task you want to add: ")
            tasks.append(new_task)
            print("Task added successfully.")
            print("Current tasks:", tasks)


        elif operation == 2:
            print("Current tasks:", tasks)
            old_task = input("Write the exact task name you want to update: ")
            if old_task in tasks:
                new_value = input("Enter the new task to replace it: ")
                index_pos = tasks.index(old_task)
                tasks[index_pos] = new_value
                print("Task updated.")
                print("Current tasks:", tasks)
            else:
                print("Task not found. Please check the spelling.")


        elif operation == 3:
            print("Current tasks:", tasks)
            delete_task = input("Write the exact task you want to delete: ")
            if delete_task in tasks:
                tasks.remove(delete_task)
                print("Task deleted.")
                print("Current tasks:", tasks)
            else:
                print("Task not found. Please check the spelling.")

        elif operation == 4:
            print("All tasks right now:")
            print(tasks)


        elif operation == 5:
            print("Closing the task manager. Bye!")
            break


        else:
            print("Wrong choice. Please enter a number from 1 to 5.")



task()
