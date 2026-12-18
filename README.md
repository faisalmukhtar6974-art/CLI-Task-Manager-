# Python CLI Task Manager

![Project banner](assets/task-manager.svg)

## Project Title and Overview

**python-cli-task-manager** is a beginner-friendly, menu-driven command-line project built with Python. It helps users organize tasks, track their statuses, group them by category, and produce a task progress report.

The project contains two separate and independently runnable programs.

## Description of Both Programs

### Program 1 — `task_manager.py`

A menu-based task manager with these features:

- Add tasks with a title, description, category, unique ID, and initial `Pending` status.
- Display all tasks or search by ID/title.
- Update task status to `Pending` or `Completed`.
- Delete tasks by ID.
- Filter tasks by `Study`, `Work`, `Personal`, or `Health`.
- Count total, pending, and completed tasks.
- Validate blank input, categories, task IDs, status choices, and menu options.

> Tasks are stored in memory while the program is running. Closing the program clears its task list.

### Program 2 — `task_summary_analyzer.py`

A standalone analyzer that asks the user to enter task information and produces:

- Total, completed, and pending task counts.
- Count of tasks in each category.
- Completion percentage.
- Separate lists of pending and completed tasks.
- Validation for task count, blank titles, category, and status.

It does not read or depend on Program 1.

## Python Concepts Used

| Concept | Application |
|---|---|
| Variables and data types | Task IDs, text, category/status strings, counts |
| `input()` and `print()` | Interactive prompts and reports |
| `if / elif / else` | Menu routing and validation |
| `while` and `for` loops | Menu repetition, input retry, task iteration |
| Functions and parameters | Separate reusable operations |
| Return values | Validated inputs and task lookups |
| Scope | `next_task_id` is updated with `global` in Program 1 |
| Strings and methods | `.strip()`, `.title()`, `.casefold()` |
| Lists | Store tasks; `.append()`, `.remove()`, and `len()` |
| Tuples | Fixed category and status options |
| Dictionaries | Store each task's fields |
| Filtering and searching | Find tasks by ID/title/category/status |
| Error handling | `try/except` for task count parsing |
| f-strings | Formatted prompts and report output |

## How to Run Both Programs

### Requirements

- Python 3.8 or newer (Python 3 recommended).
- No third-party packages are required.

### Windows (VS Code terminal / Command Prompt)

Open the repository folder in VS Code, then run either program separately:

```bash
python task_manager.py
```

```bash
python task_summary_analyzer.py
```

If your system uses the Python launcher:

```bash
py task_manager.py
py task_summary_analyzer.py
```

## Sample Input and Output

### Program 1 sample

Example interaction (selected prompts and output):

```text
CLI TASK MANAGER
1. Add a New Task
...
8. Exit
Enter your choice (1-8): 1
Enter task title: Complete Python assignment
Enter task description: Finish functions and lists practice

Categories:
1. Study
2. Work
3. Personal
4. Health
Select category (1-4): 1
Task added successfully! ID: 1

Enter your choice (1-8): 7
Task Count Report
Total tasks:     1
Pending tasks:   1
Completed tasks: 0

Enter your choice (1-8): 8
Thank you for using CLI Task Manager. Goodbye!
```

### Program 2 sample

Input:

```text
How many tasks do you want to analyze? 2

Task 1 of 2
Enter task title: Python practice
Enter category (Study/Work/Personal/Health): Study
Enter status (Pending/Completed): Completed

Task 2 of 2
Enter task title: Walk
Enter category (Study/Work/Personal/Health): Health
Enter status (Pending/Completed): Pending
```

Sample report:

```text
TASK SUMMARY & PROGRESS REPORT
Total tasks:              2
Completed tasks:          1
Pending tasks:            1
Completion percentage:    50.0%

Tasks in each category:
  Study     : 1
  Work      : 0
  Personal  : 0
  Health    : 1

Pending task list:
  - Walk [Health]

Completed task list:
  - Python practice [Study]
```

## Unit Cases & Test Cases with Test Results

Test results below are recorded from automated runs of the two programs using scripted console input (stdin). “Pass” means the expected text/result was observed in that run.

### Program 1 — `task_manager.py`

| Test | Scenario / Input | Expected result | Actual result | Status |
|---|---|---|---|---|
| P1-01 | Add valid task | Task created with ID 1, Pending status | Confirmed | Pass |
| P1-02 | Blank title then valid title | Blank title rejected; retry prompt | Confirmed | Pass |
| P1-03 | Blank description then valid description | Blank description rejected; retry prompt | Confirmed | Pass |
| P1-04 | Invalid category choice then valid choice | Invalid choice rejected | Confirmed | Pass |
| P1-05 | Display with no tasks | “No tasks available.” | Confirmed | Pass |
| P1-06 | Search existing task by ID | Matching task details displayed | Confirmed | Pass |
| P1-07 | Search unavailable ID | “Task not found.” | Confirmed | Pass |
| P1-08 | Update task status to Completed | Status updated | Confirmed | Pass |
| P1-09 | Delete existing task | Deletion confirmation | Confirmed | Pass |
| P1-10 | Invalid menu choice | Invalid menu message; program continues | Confirmed | Pass |
| P1-11 | Exit choice | Goodbye message and clean exit | Confirmed | Pass |

### Program 2 — `task_summary_analyzer.py`

| Test | Scenario / Input | Expected result | Actual result | Status |
|---|---|---|---|---|
| P2-01 | Two valid tasks, mixed statuses | Correct counts and 50% completion | Confirmed | Pass |
| P2-02 | Zero tasks | Empty report, no division error | Confirmed | Pass |
| P2-03 | Blank title followed by valid title | Blank title rejected | Confirmed | Pass |
| P2-04 | Invalid category then valid category | Invalid category rejected | Confirmed | Pass |
| P2-05 | Invalid status then valid status | Invalid status rejected | Confirmed | Pass |
| P2-06 | All tasks Completed | Completion = 100% | Confirmed | Pass |
| P2-07 | All tasks Pending | Completion = 0% | Confirmed | Pass |
| P2-08 | Multiple tasks in same category | Category count includes all tasks | Confirmed | Pass |
| P2-09 | Invalid task count input | Input error message and retry | Confirmed | Pass |

### Execution Summary

- **Automated interactive test runs:** 27 of 27 checks passed.
- **Python syntax checks:** Both `.py` files compiled successfully.
- Test inputs were supplied through scripted console input; outputs were checked for expected validation messages, task operations, counts, and percentage calculations.

## Author Details

- **GitHub Username:** `YOUR_GITHUB_USERNAME`
- **GitHub Repository URL:** `https://github.com/YOUR_GITHUB_USERNAME/python-cli-task-manager`
- **Email Address:** `YOUR_EMAIL_ADDRESS`

> Replace the author placeholders with your own GitHub username and email before publishing.
