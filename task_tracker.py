#!/usr/bin/env python3
"""
Task Tracker - a simple command-line task manager.
Tasks are stored in tasks.json in the current working directory.
Python 3.8+; no external packages required.
"""
import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

DATA_FILE = Path.cwd() / "tasks.json"
VALID_STATUSES = ("todo", "in-progress", "done")


def now():
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def load_tasks():
    if not DATA_FILE.exists():
        return []
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, list):
            raise ValueError("tasks.json must contain a JSON list.")
        return data
    except (json.JSONDecodeError, OSError, ValueError) as exc:
        print(f"Error reading {DATA_FILE.name}: {exc}", file=sys.stderr)
        sys.exit(1)


def save_tasks(tasks):
    # Write atomically so an interrupted save is less likely to corrupt the file.
    temp_file = DATA_FILE.with_suffix(".json.tmp")
    with temp_file.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4, ensure_ascii=False)
        file.write("\n")
    temp_file.replace(DATA_FILE)


def find_task(tasks, task_id):
    for task in tasks:
        if task.get("id") == task_id:
            return task
    return None


def add_task(description):
    description = description.strip()
    if not description:
        print("Error: task description cannot be empty.", file=sys.stderr)
        return 1
    tasks = load_tasks()
    next_id = max((int(task.get("id", 0)) for task in tasks), default=0) + 1
    timestamp = now()
    tasks.append({
        "id": next_id,
        "description": description,
        "status": "todo",
        "createdAt": timestamp,
        "updatedAt": timestamp
    })
    save_tasks(tasks)
    print(f'Task added successfully (ID: {next_id}): "{description}"')
    return 0


def update_task(task_id, description):
    description = description.strip()
    if not description:
        print("Error: task description cannot be empty.", file=sys.stderr)
        return 1
    tasks = load_tasks()
    task = find_task(tasks, task_id)
    if task is None:
        print(f"Error: task with ID {task_id} was not found.", file=sys.stderr)
        return 1
    task["description"] = description
    task["updatedAt"] = now()
    save_tasks(tasks)
    print(f"Task {task_id} updated successfully.")
    return 0


def delete_task(task_id):
    tasks = load_tasks()
    task = find_task(tasks, task_id)
    if task is None:
        print(f"Error: task with ID {task_id} was not found.", file=sys.stderr)
        return 1
    tasks.remove(task)
    save_tasks(tasks)
    print(f"Task {task_id} deleted successfully.")
    return 0


def mark_task(task_id, status):
    tasks = load_tasks()
    task = find_task(tasks, task_id)
    if task is None:
        print(f"Error: task with ID {task_id} was not found.", file=sys.stderr)
        return 1
    task["status"] = status
    task["updatedAt"] = now()
    save_tasks(tasks)
    print(f"Task {task_id} marked as {status}.")
    return 0


def list_tasks(status=None):
    tasks = load_tasks()
    if status:
        tasks = [task for task in tasks if task.get("status") == status]
    if not tasks:
        print("No tasks found.")
        return 0

    print(f'{"ID":<5} {"STATUS":<14} DESCRIPTION')
    print("-" * 72)
    for task in sorted(tasks, key=lambda item: int(item.get("id", 0))):
        print(f'{task.get("id", "?"):<5} {task.get("status", "todo"):<14} {task.get("description", "")}')
    return 0


def build_parser():
    parser = argparse.ArgumentParser(
        prog="task-cli",
        description="A simple CLI Task Tracker that saves tasks in a JSON file."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a new task.")
    add_parser.add_argument("description", help="Task description (use quotes for multiple words).")

    update_parser = subparsers.add_parser("update", help="Update a task description.")
    update_parser.add_argument("id", type=int, help="Task ID.")
    update_parser.add_argument("description", help="New description (use quotes for multiple words).")

    delete_parser = subparsers.add_parser("delete", help="Delete a task.")
    delete_parser.add_argument("id", type=int, help="Task ID.")

    progress_parser = subparsers.add_parser("mark-in-progress", help="Mark a task as in progress.")
    progress_parser.add_argument("id", type=int, help="Task ID.")

    done_parser = subparsers.add_parser("mark-done", help="Mark a task as done.")
    done_parser.add_argument("id", type=int, help="Task ID.")

    list_parser = subparsers.add_parser("list", help="List tasks, optionally filtered by status.")
    list_parser.add_argument("status", nargs="?", choices=("done", "todo", "in-progress"))

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "add":
        return add_task(args.description)
    if args.command == "update":
        return update_task(args.id, args.description)
    if args.command == "delete":
        return delete_task(args.id)
    if args.command == "mark-in-progress":
        return mark_task(args.id, "in-progress")
    if args.command == "mark-done":
        return mark_task(args.id, "done")
    if args.command == "list":
        return list_tasks(args.status)
    return 0


if __name__ == "__main__":
    sys.exit(main())
