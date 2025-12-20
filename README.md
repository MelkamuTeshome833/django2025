# CLI Todo App (OOP + JSON Storage)

A simple **Command Line Interface (CLI) Todo application** built using **Python** and **Object-Oriented Programming (OOP)** principles.  
All tasks are stored locally in a JSON file, so your data persists between program runs.

---

## Features

- Add a new task with a title
- View all tasks with ID, title, and completion status
- Update a task (change title or mark as completed)
- Delete a task by ID
- Persistent storage in `todos.json`
- Auto-increment IDs to prevent duplicates
- User-friendly CLI with input validation

---

## Technologies / Requirements

- Python 3.10+
- Standard Python libraries: `json`

---

## How to run

1. Clone the repository:

```bash
git clone <your-repo-link>
cd todo_app

2. Run the application

python main.py

3. Follow the menu prompts:

--- Todo App ---
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Exit

JSON ↔ Object Conversion

Serialization: Each Task object has a to_dict() method that converts the object to a dictionary so it can be saved to todos.json

task_dict = task.to_dict()

Deserialization: On startup, TodoManager.load_tasks() reads todos.json and converts each dictionary back into Task objects using Task.from_dict().

task = Task.from_dict(task_dict)

This ensures tasks are live objects in Python with full functionality

--- Todo App ---
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Exit
Input what you want to do (1-5): 1
Enter your task title: Learn OOP
Task added successfully!

Input what you want to do (1-5): 2
[1] Learn OOP - completed: False

Author

Melkamu Teshome Mamo

Built as a mini-project for OOP & JSON practice






```
