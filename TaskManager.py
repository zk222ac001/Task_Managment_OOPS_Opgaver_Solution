from Task import Task
class TaskManager:
    def __init__(self):
        self.tasks = []
        self.users = []

    def add_user(self, user):
        self.users.append(user)

    def create_task(self, title, description):
        task = Task(title, description)
        self.tasks.append(task)
        return task
    
    def assign_task(self, task, user):
        if user in self.users:
            task.assign_to(user)
        else:
            print(f"User {user} not found.")
    
    # Unassign a task from a user
    def unassign_task(self, task):
        task.assign_to(None)

    def compeleted_task(self, task):
        task.mark_completed()
            
    def remove_task(self, task):
        if task in self.tasks:
            self.tasks.remove(task)
        else:
            print(f"Task {task} not found.")
    
    # display all task 
    def display_tasks(self):
        for task in self.tasks:
            print(task)
            print("-" * 40)
    
    # Display tasks by status
    def display_tasks_by_status(self, completed=True):
        for task in self.tasks:
            if task.completed == completed:
                print(task)
                print("-" * 40)

    # Display tasks assigned to a specific user
    def display_tasks_by_user(self, user):
        for task in self.tasks:
            if task.assigned_to == user:
                print(task)
                print("-" * 40)