import json
from task import Task
class TodoManager:
    
    def __init__(self):
        self.filename="todo.json"
        self.tasks=[]
        self.next_id=1
        self.load_tasks()
        
    def load_tasks(self):
        try:
            with open("todo.json", "r")as file:
                data = json.load(file)
                self.tasks = [Task.from_dict(item) for item in data]
                if self.tasks:
                    self.next_id = max(task.id for task in self.tasks) + 1
        except (FileNotFoundError, json.JSONDecodeError):
            self.tasks = []
    def save_tasks(self):
        with open(self.filename, "w")as file:
            data = [task.to_dict() for task in self.tasks]
            json.dump(data, file,indent=4)
    def add_task(self, title):
        task =Task(self.next_id, title)
        self.tasks.append(task)
        self.next_id +=1
        self.save_tasks()
        print("task added successfully")
    def view_tasks(self):
        if not self.tasks:
            print("no tasks found")
            return
        for task in self.tasks:
            print(task)
    def update_task(self, task_id,new_title=None, completed=None):
        for task in self.tasks:
            if task.id == task_id:
                if new_title:
                    task.title=new_title
                if completed is not None:
                    task.completed= completed
                self.save_tasks()
                print(f"Task updated: {task}")
                return
        print("Task not found")
    def delete_task(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                self.tasks.remove(task)
                self.save_tasks()
                print(f"Task deleted: {task}")
                return
        print("Task not found!")
            
