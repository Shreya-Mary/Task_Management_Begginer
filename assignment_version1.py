class Task:
    def __init__(self,task_id,title,description,priority,due_date,assigned_to=None,status="To Do"):
        self.task_id=task_id
        self.title=title
        self.description=description
        self.assigned_to=assigned_to
        self.status=status
        self.priority=priority
        self.due_date=due_date

    def update_status(self,new_status):
        if new_status=="To Do" or new_status=="In Progress" or new_status=="Done":
            self.status=new_status
        else:
            print("Invalid Status")

    def update_priority(self,new_priority):
        if new_priority=="Low" or new_priority== "Medium" or  new_priority=="High":
            self.priority=new_priority
        else:
            print("Invalid priority value")
   
    def assign_to(self,user):
        self.user=user

    def display_info(self):
        return(
        f"Task ID:{self.task_id}\n"
        f"Title:{self.title}\n"
        f"Description:{self.description}\n"
        f"Status:{self.status}\n"
        f"Priority:{self.priority}\n"
        f"Due date:{self.due_date}\n"
        f"Assigned To:{self.assigned_to}\n "
        )
import uuid
class User:
    def __init__(self,name,email):
        self.user_id=str(uuid.uuid4())
        self.name=name
        self.email=email
        self.task_list=[]
   
    def add_task(self,task):
        self.task_list.append(task)

    def remove_task(self,task_to_delete):
        new_list=[]
        for i in self.task_list:
            if i.task_id !=task_to_delete:
                new_list.append(i)
        self.task_list=new_list

    def view_tasks_by_status(self,stat):
        matching=[]
        for i in self.task_list:
            if i.status==stat:
                matching.append(i)
        return matching
    

class TaskManager:
    def __init__(self):
        self.task={}
        self.users={}

    def create_task(self,title,description,priority,due_date):
        new_task=Task(title,description,priority,due_date)
        self.task[new_task.task_id]=new_task
        return new_task.task_id
 
    def delete_task(self, task_id):
    
     if task_id in self.tasks:
        task = self.tasks[task_id]
        if task.assigned_to:
            user = task.assigned_to
            user.remove_task(task_id)
        del self.tasks[task_id]
        print("Task deleted .")
     else:
        print("Task not found.")

    def get_task(self,task_id):
        if task_id in self.tasks:
            return self.tasks[task_id]
        else:
            print("Task not found")
    
    def list_all_tasks(self):
        all_tasks=[]
        for task_id in self.tasks:
            task=self.tasks[task_id]
            all_tasks.append(task)
        return all_tasks
    
    def list_tasks_by_user(self, user_id):
        if user_id in self.users:
            user = self.users[user_id]
            return user.task_list
        else:
            print("user not found")

    def list_tasks_by_status(self, status):
        matching_tasks= []
        for task_id in self.tasks:
            task = self.tasks[task_id]  
            if task.status == status:
              matching_tasks.append(task)  
        return matching_tasks

    def create_user(self, name, email):
        new_user = User(name, email)
        self.users[new_user.user_id] = new_user
        return new_user.user_id
    
    def assign_task_to_user(self,task_id,user_id):
        if task_id in self.tasks and user_id in self.users:
            task=self.tasks[task_id]
            user=self.users[user_id]

            if task.assigned_to:
                task.assigned_to.remove_task(task_id)
                task.assign_to(user)
                user.add_task(task)
                print("Task assigned")
        else:
                print("Task not found / User not found")

def main():
    tm = TaskManager()

    print(" welcome to Task Management System")


    while True:
        print("1. Create a new user")
        print("2. Add a new task")
        print("3 Assign a task to a user")
        print("4.Update task's status")
        print("5.View all tasks")
        print("6.View tasks assigned to a user")
        print("7.View tasks by status")
        print("8.Delete a task")
        print("9.Exit the system")

        choice = input("Enter your choice (1-9): ").strip()

        if choice == "1":
            print("Create a new user.")
            uid = input(" Enter a unique User ID: ").strip()
            name = input("User's name? ").strip()
            email = input("User's email address: ").strip()
            tm.create_user(uid, name, email)
            print("User created successfully!")

        elif choice == "2":
            print("Let's add a new task.")
            tid = input("Task ID: ").strip()
            title = input("Task Title: ").strip()
            des = input("Describe the task: ").strip()
            due = input("Due date (YYYY-MM-DD): ").strip()
            priority = input("Priority level (Low / Medium / High): ").strip()
            tm.create_task(tid, title, des, due, priority)

        elif choice == "3":
            print("Assign a task to someone.")
            tid = input("Task ID: ").strip()
            uid = input(" User ID to assign this task to: ").strip()
            tm.assign_task_to_user(tid, uid)

        elif choice == "4":
            print("Update a task's status.")
            tid = input("Enter Task ID: ").strip()
            new_status = input("New status (To Do / In Progress / Done): ").strip()
            task = tm.get_task(tid)
            if task:
                task.update_status(new_status)
                print("Task updated successfully!")
            else:
                print("Couldn't find a task with that ID.")

        elif choice == "5":
            print(" List of all current tasks:")
            tm.list_all_tasks()

        elif choice == "6":
            uid = input(" Enter the User ID to see their tasks: ").strip()
            tm.list_tasks_by_user(uid)

        elif choice == "7":
            status = input("Enter the task status: ").strip()
            tm.list_tasks_by_status(status)

        elif choice == "8":
            tid = input("Enter the Task ID to delete: ").strip()
            tm.delete_task(tid)
            print(" Task has been deleted")

        elif choice == "9":
            print("Thanks for using the Task Management System. ")
            break

        else:
            print("That wasn't a valid option. Please choose a number from 1 to 9.")

if __name__ == "__main__":
    main()
