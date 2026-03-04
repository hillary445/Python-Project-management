from rich.console import Console
from models.user import User
from models.project import Project
from models.task import Task

console = Console()

def add_user_menu():
    name = input("Enter name: ")
    email = input("Enter email: ")
    users = User.load_users()
    user = User(name, email)
    users.append(user)
    User.save_users(users)
    console.print(f"User added: {user}", style="green")

def list_users_menu():
    users = User.load_users()
    if not users:
        console.print("No users found", style="red")
        return
    for u in users:
        console.print(u)

def add_project_menu():
    users = User.load_users()
    if not users:
        console.print("Add a user first.", style="red")
        return
    print("Users:")
    for u in users:
        console.print(u)
    user_id = int(input("Enter user ID to assign project: "))
    if not any(u.id == user_id for u in users):
        console.print("Invalid user ID", style="red")
        return
    title = input("Project title: ")
    desc = input("Project description: ")
    due = input("Due date (YYYY-MM-DD): ")
    projects = Project.load_projects()
    project = Project(title, desc, due, user_id)
    projects.append(project)
    Project.save_projects(projects)
    console.print(f"Project added: {project}", style="green")

def list_projects_menu():
    projects = Project.load_projects()
    if not projects:
        console.print("No projects found", style="red")
        return
    for p in projects:
        console.print(p)

def add_task_menu():
    projects = Project.load_projects()
    if not projects:
        console.print("Add a project first.", style="red")
        return
    print("Projects:")
    for p in projects:
        console.print(p)
    project_id = int(input("Enter project ID for this task: "))
    if not any(p.id == project_id for p in projects):
        console.print("Invalid project ID", style="red")
        return
    assigned_to = input("Assign to (user name): ")
    title = input("Task title: ")
    tasks = Task.load_tasks()
    task = Task(title, assigned_to, project_id)
    tasks.append(task)
    Task.save_tasks(tasks)
    console.print(f"Task added: {task}", style="green")

def complete_task_menu():
    tasks = Task.load_tasks()
    if not tasks:
        console.print("No tasks found", style="red")
        return
    for t in tasks:
        console.print(t)
    task_id = int(input("Enter task ID to mark as completed: "))
    task = next((t for t in tasks if t.id == task_id), None)
    if not task:
        console.print("Task not found", style="red")
        return
    task.status = "Completed"
    Task.save_tasks(tasks)
    console.print(f"Task completed: {task}", style="green")

def list_tasks_menu():
    tasks = Task.load_tasks()
    if not tasks:
        console.print("No tasks found", style="red")
        return
    for t in tasks:
        console.print(t)

def menu():
    while True:
        console.print("\n[bold cyan]Project Manager[/bold cyan]")
        console.print("1. Add User")
        console.print("2. List Users")
        console.print("3. Add Project")
        console.print("4. List Projects")
        console.print("5. Add Task")
        console.print("6. Complete Task")
        console.print("7. List Tasks")
        console.print("0. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_user_menu()
        elif choice == "2":
            list_users_menu()
        elif choice == "3":
            add_project_menu()
        elif choice == "4":
            list_projects_menu()
        elif choice == "5":
            add_task_menu()
        elif choice == "6":
            complete_task_menu()
        elif choice == "7":
            list_tasks_menu()
        elif choice == "0":
            console.print("Goodbye!", style="yellow")
            break
        else:
            console.print("Invalid choice, try again.", style="red")

if __name__ == "__main__":
    menu()