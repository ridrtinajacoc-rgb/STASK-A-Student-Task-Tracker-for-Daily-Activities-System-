def main_menu():
    """Displays the main menu and gets user choice."""
    print("\nMain Menu:")
    print("1. Add Task")
    print("2. View Task")
    print("3. Edit Task")
    print("4. Delete Task")
    print("5. Exit")
    choice = input("Enter your choice: ")
    return choice

# Initialize an empty list to store tasks
tasks = []

def add_task():
    """Allows user to add a new task."""
    task_name = input("Enter task name: ").strip()
    task_description = input("Enter task description: ").strip()
    task_due_date = input("Enter task due date: ").strip()

    # Create a dictionary to store the task details
    task = {
        'name': task_name,
        'description': task_description,
        'due_date': task_due_date
    }

    # Add the task to the list
    tasks.append(task)

    print("Task Added Successfully!")

def view_task():
    """Allows user to view a task."""
    task_name = input("Enter task name to view: ").strip()
    found = False
    for task in tasks:
        if task['name'] == task_name:
            print("\nTask Details:")
            print(f"Name: {task['name']}")
            print(f"Description: {task['description']}")
            print(f"Due Date: {task['due_date']}")
            found = True
            break  # Exit the loop once the task is found

    if not found:
        print("Task Not Found")

def edit_task():
    """Allows user to edit an existing task."""
    task_name = input("Enter task name to edit: ").strip()
    found = False
    for i, task in enumerate(tasks):
        if task['name'] == task_name:
            print("Enter new details (leave blank to keep current):")
            new_name = input(f"New name (current: {task['name']}): ").strip()
            new_description = input(f"New description (current: {task['description']}): ").strip()
            new_due_date = input(f"New due date (current: {task['due_date']}): ").strip()

            if new_name:
                tasks[i]['name'] = new_name
            if new_description:
                tasks[i]['description'] = new_description
            if new_due_date:
                tasks[i]['due_date'] = new_due_date

            print("Task Updated Successfully!")
            found = True
            break  # Exit the loop once the task is found

    if not found:
        print("Task Not Found")

def delete_task():
    """Allows user to delete a task."""
    task_name = input("Enter task name to delete: ").strip()
    found = False
    for i, task in enumerate(tasks):
        if task['name'] == task_name:
            del tasks[i]
            print("Task Deleted Successfully!")
            found = True
            break  # Exit the loop once the task is found

    if not found:
        print("Task Not Found")

# Main program loop
while True:
    choice = main_menu()
    if choice == '1':
        add_task()
    elif choice == '2':
        view_task()
    elif choice == '3':
        edit_task()
    elif choice == '4':
        delete_task()
    elif choice == '5':
        print("Exiting program.")
        break
    else:
        print("Invalid choice. Please try again.")