# Day 3: Task Manager with JSON Persistence

**Python Programming Internship**

## Project Overview

A command-line Task Manager built using Python. It allows users to create, manage, organize, and track daily tasks. All task records are stored in a JSON file, ensuring that data remains available even after the program is closed.

## Features

- Add new tasks with unique numeric IDs.
- Assign High, Medium, or Low priority.
- Display pending tasks before completed tasks.
- Sort tasks according to priority.
- Mark tasks as completed.
- Delete tasks using their IDs.
- Automatically save changes to JSON.
- Load previously saved tasks when the program starts.
- Handle missing or corrupted JSON files gracefully.
- Create a backup of corrupted JSON data.
- Preserve existing backup files.
- Prevent deleted task IDs from being reused using `last_task_id.txt`.
- Validate user input, task titles, priorities, and task IDs.

## Technologies Used

- Python 3
- JSON
- OS module
- DateTime module
- Command-Line Interface (CLI)

## Project Structure

```text
Day-03/
│
├── task_manager.py
├── tasks.json
├── tasks_backup.json
├── last_task_id.txt
├── README.md
└── sample_output.txt
```

## Task Data Structure

Each task is stored as a Python dictionary containing the following fields:

| Field | Description |
|---|---|
| id | Unique numeric task identifier |
| title | Task description |
| priority | High, Medium, or Low |
| done | Boolean completion status |
| created_at | Task creation date |

Tasks are stored in a list of dictionaries and converted into JSON for persistent storage.

## JSON File Format Example

```json
[
    {
        "id": 1,
        "title": "Complete Python assignment",
        "priority": "High",
        "done": false,
        "created_at": "2026-12-31"
    },
    {
        "id": 2,
        "title": "Prepare internship report",
        "priority": "Medium",
        "done": false,
        "created_at": "2026-12-31"
    }
]
```

## Application Menu

The application provides the following menu options:

1. Add Task
2. List Tasks
3. Mark Task Done
4. Delete Task
5. Exit

## Data Persistence

The application uses Python's built-in `json` module to store task records in `tasks.json`.

- `load_tasks()` loads previously saved tasks.
- `save_tasks()` writes task data using formatted JSON.
- Changes are saved automatically after task operations.
- Existing tasks are loaded when the application starts.

This ensures that task records remain available across multiple program executions.

## Unique Task ID Management

The application uses `last_task_id.txt` to preserve the last assigned task ID.

The next task ID is generated using the highest existing task ID and the saved ID counter. This prevents deleted task IDs from being reused, even after restarting the application.

## Error Handling

The application handles the following situations:

- Missing JSON file: Starts with an empty task list.
- Corrupted JSON file: Attempts to back up the corrupted file as `tasks_backup.json`.
- Existing backup file: Preserves the existing backup instead of overwriting it.
- Empty task title: Rejects the input.
- Invalid priority: Requests a valid priority selection.
- Invalid menu choice: Displays an error message.
- Invalid task ID: Rejects incorrect task identifiers.
- Already completed task: Prevents marking it completed again.
- Non-existing task: Displays an appropriate message.

## How to Run

Make sure Python 3 is installed on your system.

Open a terminal inside the `Day-03` directory and execute:

```bash
python task_manager.py
```

## Testing Performed

The following tests were performed successfully:

1. Added multiple tasks with different priorities.
2. Displayed all tasks.
3. Verified pending tasks appear before completed tasks.
4. Marked a pending task as completed.
5. Deleted a task using its ID.
6. Tested invalid menu selections.
7. Verified data persistence across multiple program runs.
8. Tested recovery from corrupted JSON data.
9. Verified that an existing backup file is preserved.
10. Verified unique ID generation after deleting a task.
11. Confirmed that the next task received ID 3 instead of reusing deleted ID 2.

## Sample Output

The `sample_output.txt` file contains terminal output demonstrating:

- Initial task creation.
- Task listing.
- Data persistence after restarting the program.
- Marking tasks as completed.
- Deleting tasks.
- Invalid menu input handling.
- Unique task ID generation.

## How to Reset Data

To reset the application:

1. Close the program.
2. Delete the following files:
   - `tasks.json`
   - `tasks_backup.json`
   - `last_task_id.txt`
3. Run the application again.

The application will start with an empty task list. New tasks will be saved automatically.

## Limitations

- Task records are stored locally in JSON files.
- The application does not support multiple users.
- Cloud synchronization is not available.
- It does not use a database.

## Learning Outcomes

Through this project, I practiced:

- Python functions and conditional statements.
- Lists and dictionaries.
- File handling.
- JSON serialization and deserialization.
- Exception handling.
- Input validation.
- Data persistence.
- Unique ID management.
- Building interactive command-line applications.

---

**Project:** Day 3 – Task Manager with JSON Persistence  
**Program:** Python Programming Internship  
**Language:** Python 3