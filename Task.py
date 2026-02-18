class Task:
    def __init__(self, title, description):
        self.title = title
        self.description = description
        self.assigned_to = None
        self.completed = False
      
     # Method to assign the task to a user 
    def assign_to(self, user):
        self.assigned_to = user
        user.send_email_notification(self)
        
    # Method to unassign the task from a user 
    def unassign(self):
        self.assigned_to = None

    def __str__(self):
        status = "Completed" if self.completed else "Pending"
        assigned = f'Assigned to: {self.assigned_to}' if self.assigned_to else 'Unassigned'
        print("-" * 40)
        return f"Task: {self.title}\nDescription: {self.description}\nStatus: {status}\nAssigned to: {assigned}"