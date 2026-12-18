"""
CLI Task Manager
A menu-driven task organizer using lists, tuples, functions, and validation.
"""

CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")
tasks = []
next_task_id = 1


def get_non_empty(prompt):
    """Return non-empty text entered by the user."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")


def choose_category():
    """Ask the user to choose a valid task category."""
    while True:
        print("\nCategories:")
        for number, category in enumerate(CATEGORIES, start=1):
            print(f"{number}. {category}")
        choice = input("Select category (1-4): ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(CATEGORIES):
            return CATEGORIES[int(choice) - 1]
        print("Invalid category selection. Choose a number from 1 to 4.")


def find_task_by_id(task_id):
    """Find a task by ID; return the task or None."""
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def display_task(task):
    """Print the details of one task."""
    print("-" * 42)
    print(f"Task ID:     {task['id']}")
    print(f"Title:       {task['title']}")
    print(f"Description: {task['description']}")
    print(f"Category:    {task['category']}")
    print(f"Status:      {task['status']}")
    print("-" * 42)


def add_task():
    """Create and store a new task."""
    global next_task_id
    title = get_non_empty("Enter task title: ")
    description = get_non_empty("Enter task description: ")
    category = choose_category()
    task = {
        "id": next_task_id,
        "title": title,
        "description": description,
        "category": category,
        "status": "Pending",
    }
    tasks.append(task)
    print(f"Task added successfully! ID: {next_task_id}")
    next_task_id += 1


def display_all_tasks():
    """Display every stored task."""
    if not tasks:
        print("No tasks available.")
        return
    print(f"\nAll Tasks ({len(tasks)}):")
    for task in tasks:
        display_task(task)


def search_task():
    """Search for a task using its ID or title."""
    if not tasks:
        print("No tasks available to search.")
        return
    query = input("Enter task ID or title to search: ").strip()
    if query.isdigit():
        task = find_task_by_id(int(query))
        if task:
            display_task(task)
        else:
            print("Task not found.")
        return

    matches = [task for task in tasks if query.casefold() in task["title"].casefold()]
    if matches:
        for task in matches:
            display_task(task)
    else:
        print("Task not found.")


def update_task_status():
    """Update a task's status after validating ID and selection."""
    raw_id = input("Enter task ID to update: ").strip()
    if not raw_id.isdigit():
        print("Invalid task ID. Enter a number.")
        return
    task = find_task_by_id(int(raw_id))
    if task is None:
        print("Task ID not found.")
        return

    print("1. Pending")
    print("2. Completed")
    choice = input("Select new status (1-2): ").strip()
    if choice == "1":
        task["status"] = "Pending"
    elif choice == "2":
        task["status"] = "Completed"
    else:
        print("Invalid status selection.")
        return
    print(f"Task {task['id']} status updated to {task['status']}.")


def delete_task():
    """Delete a task after checking its ID."""
    raw_id = input("Enter task ID to delete: ").strip()
    if not raw_id.isdigit():
        print("Invalid task ID. Enter a number.")
        return
    task = find_task_by_id(int(raw_id))
    if task is None:
        print("Task ID not found.")
        return
    tasks.remove(task)
    print(f"Task {task['id']} deleted successfully.")


def display_tasks_by_category():
    """Show tasks matching a selected category."""
    category = choose_category()
    matching_tasks = [task for task in tasks if task["category"] == category]
    if not matching_tasks:
        print(f"No tasks found in the {category} category.")
        return
    print(f"\nTasks in {category}:")
    for task in matching_tasks:
        display_task(task)


def count_tasks():
    """Print total, pending, and completed task counts."""
    total = len(tasks)
    pending = sum(1 for task in tasks if task["status"] == "Pending")
    completed = sum(1 for task in tasks if task["status"] == "Completed")
    print("\nTask Count Report")
    print(f"Total tasks:     {total}")
    print(f"Pending tasks:   {pending}")
    print(f"Completed tasks: {completed}")


def show_menu():
    """Display the main menu."""
    print("\n" + "=" * 42)
    print("          CLI TASK MANAGER")
    print("=" * 42)
    print("1. Add a New Task")
    print("2. Display All Tasks")
    print("3. Search for a Task")
    print("4. Update Task Status")
    print("5. Delete a Task")
    print("6. Display Tasks by Category")
    print("7. Count Tasks")
    print("8. Exit")
    print("=" * 42)


def main():
    """Run the application until the user chooses Exit."""
    while True:
        show_menu()
        choice = input("Enter your choice (1-8): ").strip()
        if choice == "1":
            add_task()
        elif choice == "2":
            display_all_tasks()
        elif choice == "3":
            search_task()
        elif choice == "4":
            update_task_status()
        elif choice == "5":
            delete_task()
        elif choice == "6":
            display_tasks_by_category()
        elif choice == "7":
            count_tasks()
        elif choice == "8":
            print("Thank you for using CLI Task Manager. Goodbye!")
            break
        else:
            print("Invalid menu choice. Please select 1-8.")


if __name__ == "__main__":
    main()
