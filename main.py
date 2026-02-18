
from TaskManager import TaskManager
from User import User
if __name__ == "__main__":
    manager = TaskManager()
    
    # Create users and add them to the manager
    user1 = User("Niklas", "zk@zealand.dk")
    user2 = User("mert", "mert@zealand.dk")
    user3 = User("simon", "simon@zealand.dk" )
    
    manager.add_user(user1)
    manager.add_user(user2)
    manager.add_user(user3)
    
    # add task to the manager
    task1 = manager.create_task("Task 1 : Implement Login", "Implement the login functionality for the application.")
    task2 = manager.create_task("Task 2 : Design UI", "Design the user interface for the application.")
    task3 = manager.create_task("Task 3 : Write Tests", "Write unit tests for the application.")
    task4 = manager.create_task("Task 4 : Deploy Application", "Deploy the application to the production environment.")
    
    # assign task to user
    manager.assign_task(task1, user1)
    manager.assign_task(task2, user2)
    manager.assign_task(task3, user3)
    manager.assign_task(task4, user2)
    
    # mark task as completed
    manager.compeleted_task(task1)
    manager.compeleted_task(task2)
    
    # remove task from the manager
    # manager.remove_task(task1)
    
    # display all tasks
    manager.display_tasks()
    
    # display tasks by status
    print("\nCompleted Tasks:")
    manager.display_tasks_by_status(completed=True)
    
    print("\nPending Tasks:")
    manager.display_tasks_by_status(completed=False)
    
    # unassign a task from a user
    manager.unassign_task(task4)
