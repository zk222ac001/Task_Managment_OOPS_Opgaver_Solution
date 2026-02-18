class User:
    def __init__(self, name , email ):
        self.name = name 
        self.email = email 
    
    def send_email_notification(self, task):
        print(f"📧 Email sent to {self.email}")
        print(f"Hello {self.name},")
        print(f"You have been assigned a new task:")
        print(f"- {task.title}")
        print("-" * 40)      

    def __str__(self):
        return self.name