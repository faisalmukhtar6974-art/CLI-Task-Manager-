"""
Task Summary and Progress Analyzer
Independent program that collects task data and generates a report.
"""

CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")


def get_task_count():
    """Read a non-negative integer task count."""
    while True:
        raw_value = input("How many tasks do you want to analyze? ").strip()
        try:
            count = int(raw_value)
            if count < 0:
                print("Task count cannot be negative.")
            else:
                return count
        except ValueError:
            print("Invalid input. Enter a whole number (0 or greater).")


def get_non_empty_title():
    """Read a title and reject blank input."""
    while True:
        title = input("Enter task title: ").strip()
        if title:
            return title
        print("Task title cannot be empty. Please try again.")


def get_category():
    """Read and validate a category."""
    while True:
        value = input("Enter category (Study/Work/Personal/Health): ").strip().title()
        if value in CATEGORIES:
            return value
        print("Invalid category. Choose Study, Work, Personal, or Health.")


def get_status():
    """Read and validate a status."""
    while True:
        value = input("Enter status (Pending/Completed): ").strip().title()
        if value in STATUSES:
            return value
        print("Invalid status. Choose Pending or Completed.")


def collect_tasks(count):
    """Collect count tasks and return them as a list of dictionaries."""
    collected_tasks = []
    for number in range(1, count + 1):
        print(f"\nTask {number} of {count}")
        task = {
            "title": get_non_empty_title(),
            "category": get_category(),
            "status": get_status(),
        }
        collected_tasks.append(task)
    return collected_tasks


def generate_report(collected_tasks):
    """Calculate and print summary information."""
    total = len(collected_tasks)
    completed_tasks = [task for task in collected_tasks if task["status"] == "Completed"]
    pending_tasks = [task for task in collected_tasks if task["status"] == "Pending"]
    category_counts = {category: 0 for category in CATEGORIES}

    for task in collected_tasks:
        category_counts[task["category"]] += 1

    completion_percentage = (len(completed_tasks) / total * 100) if total else 0.0

    print("\n" + "=" * 46)
    print("       TASK SUMMARY & PROGRESS REPORT")
    print("=" * 46)
    print(f"Total tasks:              {total}")
    print(f"Completed tasks:          {len(completed_tasks)}")
    print(f"Pending tasks:            {len(pending_tasks)}")
    print(f"Completion percentage:    {completion_percentage:.1f}%")

    print("\nTasks in each category:")
    for category in CATEGORIES:
        print(f"  {category:<10}: {category_counts[category]}")

    print("\nPending task list:")
    if pending_tasks:
        for task in pending_tasks:
            print(f"  - {task['title']} [{task['category']}]")
    else:
        print("  None")

    print("\nCompleted task list:")
    if completed_tasks:
        for task in completed_tasks:
            print(f"  - {task['title']} [{task['category']}]")
    else:
        print("  None")
    print("=" * 46)


def main():
    """Program entry point."""
    count = get_task_count()
    if count == 0:
        print("\nNo tasks selected. Generating an empty report.")
    collected_tasks = collect_tasks(count)
    generate_report(collected_tasks)


if __name__ == "__main__":
    main()
