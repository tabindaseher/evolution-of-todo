"""
Main CLI Application for the Todo Console App
Provides a menu-driven interface for task management
"""
from src.services.task_service import TaskService


class TodoApp:
    def __init__(self):
        """Initialize the Todo application with a task service"""
        self.task_service = TaskService()

    def display_menu(self):
        """Display the main menu options"""
        print("\n--- Todo Console App ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete/Incomplete")
        print("6. Exit")
        print("------------------------")

    def get_user_choice(self):
        """Get and validate user menu choice"""
        try:
            choice = input("Enter your choice (1-6): ").strip()
            return int(choice)
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 6.")
            return None

    def add_task(self):
        """Handle adding a new task"""
        print("\n--- Add New Task ---")
        title = input("Enter task title (required): ").strip()

        # Validate title is not empty
        while not title:
            print("Title cannot be empty.")
            title = input("Enter task title (required): ").strip()

        description = input("Enter task description (optional, press Enter to skip): ").strip()
        # If description is empty, use an empty string

        try:
            task = self.task_service.add_task(title, description)
            print(f"Task added: {task.id} - {task.title}")
        except ValueError as e:
            print(f"Error: {e}")

    def view_tasks(self):
        """Handle viewing all tasks"""
        print("\n--- All Tasks ---")
        tasks = self.task_service.get_all_tasks()

        if not tasks:
            print("No tasks found.")
        else:
            for task in tasks:
                status = "Complete" if task.completed else "Incomplete"
                print(f"ID: {task.id} | Title: {task.title} | Status: {status} | Description: {task.description}")

    def update_task(self):
        """Handle updating an existing task"""
        print("\n--- Update Task ---")
        try:
            task_id = int(input("Enter task ID to update: "))
        except ValueError:
            print("Invalid input. Please enter a valid task ID.")
            return

        # Check if task exists
        task = self.task_service.get_task_by_id(task_id)
        if task is None:
            print("Task ID not found.")
            return

        print(f"Current task: {task.title}")
        new_title = input(f"Enter new title (or press Enter to keep '{task.title}'): ").strip()
        new_description = input(f"Enter new description (or press Enter to keep '{task.description}'): ").strip()

        # If user pressed Enter without typing anything, retain the existing value
        if not new_title:
            new_title = None
        if not new_description:
            new_description = None

        updated_task = self.task_service.update_task(task_id, new_title, new_description)
        if updated_task:
            print(f"Task updated: {updated_task.id} - {updated_task.title}")
        else:
            print("Task ID not found.")

    def delete_task(self):
        """Handle deleting a task"""
        print("\n--- Delete Task ---")
        try:
            task_id = int(input("Enter task ID to delete: "))
        except ValueError:
            print("Invalid input. Please enter a valid task ID.")
            return

        # Check if task exists
        task = self.task_service.get_task_by_id(task_id)
        if task is None:
            print("Task ID not found.")
            return

        success = self.task_service.delete_task(task_id)
        if success:
            print(f"Task deleted: {task_id} - {task.title}")
        else:
            print("Task ID not found.")

    def toggle_task_status(self):
        """Handle toggling task completion status"""
        print("\n--- Toggle Task Status ---")
        try:
            task_id = int(input("Enter task ID to toggle: "))
        except ValueError:
            print("Invalid input. Please enter a valid task ID.")
            return

        # Check if task exists
        task = self.task_service.get_task_by_id(task_id)
        if task is None:
            print("Task ID not found.")
            return

        updated_task = self.task_service.toggle_task_status(task_id)
        if updated_task:
            status = "Complete" if updated_task.completed else "Incomplete"
            print(f"Task {updated_task.id} - {updated_task.title} marked {status}")
        else:
            print("Task ID not found.")

    def run(self):
        """Run the main application loop"""
        print("Welcome to the Todo Console App!")
        print("This is a simple in-memory todo application.")

        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == 1:
                self.add_task()
            elif choice == 2:
                self.view_tasks()
            elif choice == 3:
                self.update_task()
            elif choice == 4:
                self.delete_task()
            elif choice == 5:
                self.toggle_task_status()
            elif choice == 6:
                print("Thank you for using the Todo Console App. Goodbye!")
                break
            else:
                if choice is not None:  # Only show error if input was a number but out of range
                    print("Invalid choice. Please enter a number between 1 and 6.")


def main():
    """Main function to start the application"""
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()