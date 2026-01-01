import sys
from .storage import InMemoryStore
from .models import Status

class TodoCLI:
    def __init__(self):
        self.store = InMemoryStore()

    def print_menu(self):
        print("\n--- Todo App Menu ---")
        print("1. Add Task")
        print("2. List Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")
        print("---------------------")

    def add_task_flow(self):
        title = input("Enter task title: ").strip()
        if not title:
            print("Error: Title cannot be empty.")
            return

        description = input("Enter description (optional): ").strip()
        task = self.store.add_task(title, description)
        print(f"Task added successfully! ID: {task.id}")

    def list_tasks_flow(self):
        tasks = self.store.get_all_tasks()
        if not tasks:
            print("No tasks found.")
            return

        print("\nYour Tasks:")
        for t in tasks:
            status_icon = "[x]" if t.status == Status.COMPLETED else "[ ]"
            print(f"{t.id}. {status_icon} {t.title} (Created: {t.created_at[:19]})")

    def complete_task_flow(self):
        try:
            task_id = int(input("Enter task ID to complete: ").strip())
            if self.store.complete_task(task_id):
                print(f"Task {task_id} completed!")
            else:
                print(f"Error: Task ID {task_id} not found.")
        except ValueError:
            print("Error: Please enter a valid numeric ID.")

    def delete_task_flow(self):
        try:
            task_id = int(input("Enter task ID to delete: ").strip())
            if self.store.delete_task(task_id):
                print(f"Task {task_id} deleted!")
            else:
                print(f"Error: Task ID {task_id} not found.")
        except ValueError:
            print("Error: Please enter a valid numeric ID.")

    def run(self):
        while True:
            self.print_menu()
            choice = input("Select an option: ").strip()

            if choice == "1":
                self.add_task_flow()
            elif choice == "2":
                self.list_tasks_flow()
            elif choice == "3":
                self.complete_task_flow()
            elif choice == "4":
                self.delete_task_flow()
            elif choice == "5":
                print("Exiting...")
                sys.exit(0)
            else:
                print("Invalid choice. Please try again.")
