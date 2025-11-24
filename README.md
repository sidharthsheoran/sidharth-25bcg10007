Simple Task Manager (Python)
Author => Sidharth 
This is a beginner-friendly Python program that allows you to manage your daily tasks directly through the terminal.
You can add, update, delete, and view tasks easily using a menu-based system.

📌 Features

Add multiple tasks at the beginning

Add new tasks anytime

Update existing tasks

Delete tasks

View all tasks

Beginner-friendly structure

Includes input validation to avoid crashes

🖼️ Screenshots
Program Code Preview

<img width="653" height="484" alt="Screenshot 2025-11-24 233322" src="https://github.com/user-attachments/assets/296db241-b5fc-4e28-8ce9-e4f910f96e13" />


<img width="747" height="851" alt="Screenshot 2025-11-24 233156" src="https://github.com/user-attachments/assets/a8c1e746-e675-4a2e-8460-1cfa36761efe" />


<img width="816" height="875" alt="Screenshot 2025-11-24 233143" src="https://github.com/user-attachments/assets/62dac9e9-f53e-411e-9ecf-433ca7cf9c6f" />


▶️ How the Program Works

The user enters how many tasks they want to add initially.

Each task is stored in a Python list.

A menu appears with options:

Add new task

Update a task

Delete a task

View all tasks

Exit the program

The program keeps running until the user selects Exit (5).

🧠 Code Summary

Uses loops for continuous operation

Uses try/except to handle invalid input

Uses list functions like append(), remove(), and index()

Great for absolute beginners learning Python basics

▶️ Running the Program

Save your code as:

task_manager.py


Run it using:

python task_manager.py

📄 Example Output
----- WELCOME TO SIMPLE TASK MANAGER -----
How many tasks do you want to add first? 2
Enter task 1: study
Enter task 2: go to attend the class

Your tasks for today are:
['study', 'go to attend the class']

What do you want to do now?
1 - Add a new task
2 - Update an existing task
3 - Delete a task
4 - View all tasks
5 - Exit the program
