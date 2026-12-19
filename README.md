# Task Tracker (Python CLI)

A simple command-line task manager for the Roadmap.sh Task Tracker project.
It uses positional command-line arguments and stores all tasks in `tasks.json`.

## Requirements

- Python 3.8 or newer
- No external libraries are needed

## Run the project

Open a terminal in this folder.

**Windows:**
```bash
py task_tracker.py add "Buy groceries"
py task_tracker.py list
```

**macOS / Linux:**
```bash
python3 task_tracker.py add "Buy groceries"
python3 task_tracker.py list
```

## Commands

| Command | What it does |
|---|---|
| `add "description"` | Adds a new task with `todo` status |
| `update ID "description"` | Changes a task description |
| `delete ID` | Deletes a task |
| `mark-in-progress ID` | Marks a task as `in-progress` |
| `mark-done ID` | Marks a task as `done` |
| `list` | Shows all tasks |
| `list done` | Shows completed tasks |
| `list todo` | Shows tasks not yet done |
| `list in-progress` | Shows tasks currently in progress |

## Example workflow

```bash
python task_tracker.py add "Complete Python assignment"
python task_tracker.py add "Read chapter 2"
python task_tracker.py list
python task_tracker.py mark-in-progress 1
python task_tracker.py mark-done 1
python task_tracker.py update 2 "Read chapter 2 and make notes"
python task_tracker.py list done
python task_tracker.py list todo
python task_tracker.py list in-progress
python task_tracker.py delete 2
```

On Windows, you can replace `python` with `py` if that is how Python is installed.

## JSON storage format

Each task contains:
- `id`: unique numeric ID
- `description`: task text
- `status`: `todo`, `in-progress`, or `done`
- `createdAt`: creation date and time
- `updatedAt`: last update date and time

The JSON file is created/updated automatically in the current working directory (the folder from which you run the command).
Do not delete or manually corrupt `tasks.json` while the application is running.
Project URL: https://roadmap.sh/projects/task-tracker
