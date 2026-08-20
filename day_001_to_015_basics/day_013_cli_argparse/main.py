"""Day 013: Command-Line Interfaces with Argparse

Reference Implementation: Production CLI Task & Todo Management Tool
Demonstrates argparse subparsers, flag options, JSON file persistence,
exit codes, and CRUD operations in Python 3.11+.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

DEFAULT_STORAGE_PATH: Path = Path("./tasks_db.json")


# ---------------------------------------------------------------------------
# Storage & Persistence Layer
# ---------------------------------------------------------------------------


def load_tasks(storage_path: Path = DEFAULT_STORAGE_PATH) -> list[dict[str, Any]]:
    """Load tasks list from JSON storage file."""
    if not storage_path.exists():
        return []
    try:
        content = storage_path.read_text(encoding="utf-8")
        return json.loads(content) if content.strip() else []
    except (json.JSONDecodeError, OSError):
        return []


def save_tasks(tasks: list[dict[str, Any]], storage_path: Path = DEFAULT_STORAGE_PATH) -> None:
    """Save tasks list to JSON storage file."""
    storage_path.write_text(json.dumps(tasks, indent=2), encoding="utf-8")


# ---------------------------------------------------------------------------
# Business Logic Functions
# ---------------------------------------------------------------------------


def add_task(
    tasks: list[dict[str, Any]],
    title: str,
    priority: str = "med",
    category: str = "General",
) -> dict[str, Any]:
    """Add a new task with unique auto-incrementing ID."""
    clean_title = title.strip()
    if not clean_title:
        raise ValueError("Task title cannot be empty.")

    next_id = max((t["id"] for t in tasks), default=0) + 1
    new_task = {
        "id": next_id,
        "title": clean_title,
        "priority": priority.lower(),
        "category": category.strip().title(),
        "completed": False,
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    tasks.append(new_task)
    return new_task


def complete_task(tasks: list[dict[str, Any]], task_id: int) -> bool:
    """Mark a task as completed by ID."""
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            return True
    return False


def delete_task(tasks: list[dict[str, Any]], task_id: int) -> bool:
    """Remove a task from the list by ID."""
    for idx, task in enumerate(tasks):
        if task["id"] == task_id:
            tasks.pop(idx)
            return True
    return False


def filter_tasks(
    tasks: list[dict[str, Any]],
    status: str | None = None,
    category: str | None = None,
) -> list[dict[str, Any]]:
    """Filter tasks by completion status ('completed', 'pending') and category."""
    filtered = tasks

    if status == "completed":
        filtered = [t for t in filtered if t.get("completed") is True]
    elif status == "pending":
        filtered = [t for t in filtered if t.get("completed") is False]

    if category:
        cat_clean = category.strip().lower()
        filtered = [t for t in filtered if t.get("category", "").lower() == cat_clean]

    return filtered


# ---------------------------------------------------------------------------
# CLI Parser Definition
# ---------------------------------------------------------------------------


def create_parser() -> argparse.ArgumentParser:
    """Construct the command-line argument parser with all subparsers."""
    parser = argparse.ArgumentParser(
        prog="task-cli",
        description="🚀 Production CLI Task & Todo Management Tool",
    )
    subparsers = parser.add_subparsers(dest="command", required=True, help="Available actions")

    # Command: add
    add_cmd = subparsers.add_parser("add", help="Add a new task")
    add_cmd.add_argument("title", type=str, help="Title of the task")
    add_cmd.add_argument("-p", "--priority", choices=["low", "med", "high"], default="med", help="Priority level")
    add_cmd.add_argument("-c", "--category", default="General", help="Category name")

    # Command: list
    list_cmd = subparsers.add_parser("list", help="List and filter tasks")
    list_cmd.add_argument("-s", "--status", choices=["all", "pending", "completed"], default="all", help="Filter by status")
    list_cmd.add_argument("-c", "--category", default=None, help="Filter by category")

    # Command: complete
    complete_cmd = subparsers.add_parser("complete", help="Mark a task as complete")
    complete_cmd.add_argument("id", type=int, help="Task ID to mark complete")

    # Command: delete
    delete_cmd = subparsers.add_parser("delete", help="Delete a task by ID")
    delete_cmd.add_argument("id", type=int, help="Task ID to delete")

    return parser


def main(argv: list[str] | None = None) -> int:
    """CLI execution entrypoint."""
    parser = create_parser()
    args = parser.parse_args(argv)
    tasks = load_tasks()

    if args.command == "add":
        new_task = add_task(tasks, args.title, priority=args.priority, category=args.category)
        save_tasks(tasks)
        print(f"✅ Added task #{new_task['id']}: '{new_task['title']}' [{new_task['priority'].upper()}]")
        return 0

    elif args.command == "complete":
        if complete_task(tasks, args.id):
            save_tasks(tasks)
            print(f"🎉 Task #{args.id} marked as completed!")
            return 0
        else:
            print(f"❌ Error: Task #{args.id} not found.", file=sys.stderr)
            return 1

    elif args.command == "delete":
        if delete_task(tasks, args.id):
            save_tasks(tasks)
            print(f"🗑️ Task #{args.id} deleted successfully.")
            return 0
        else:
            print(f"❌ Error: Task #{args.id} not found.", file=sys.stderr)
            return 1

    elif args.command == "list":
        status_filter = None if args.status == "all" else args.status
        filtered = filter_tasks(tasks, status=status_filter, category=args.category)

        if not filtered:
            print("No matching tasks found.")
            return 0

        print("\n" + "=" * 60)
        print(f"{'ID':<4} {'STATUS':<10} {'PRIORITY':<10} {'CATEGORY':<12} {'TITLE'}")
        print("=" * 60)
        for t in filtered:
            st = "[DONE]" if t["completed"] else "[PENDING]"
            print(f"{t['id']:<4} {st:<10} {t['priority'].upper():<10} {t['category']:<12} {t['title']}")
        print("=" * 60 + "\n")
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())
