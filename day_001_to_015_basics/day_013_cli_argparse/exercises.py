"""Day 013: Command-Line Interfaces with Argparse

Student Exercise Skeleton
Complete the TODO sections below. Use pytest to check your solutions:
    pytest day_001_to_015_basics/day_013_cli_argparse/test_solution.py -v
"""

from __future__ import annotations

import argparse
from typing import Any


def add_task(
    tasks: list[dict[str, Any]],
    title: str,
    priority: str = "med",
    category: str = "General",
) -> dict[str, Any]:
    """Add a new task with unique auto-incrementing ID.

    Requirements:
    - If title is empty/whitespace, raise ValueError("Task title cannot be empty.").
    - Compute next_id = max ID in tasks + 1 (or 1 if tasks is empty).
    - Create task dict: {"id": next_id, "title": title.strip(), "priority": priority.lower(), "category": category.title(), "completed": False}.
    - Append to tasks and return task dict.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def complete_task(tasks: list[dict[str, Any]], task_id: int) -> bool:
    """Mark task completed by ID. Return True if found and updated, False otherwise."""
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def delete_task(tasks: list[dict[str, Any]], task_id: int) -> bool:
    """Delete task by ID. Return True if removed, False otherwise."""
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def filter_tasks(
    tasks: list[dict[str, Any]],
    status: str | None = None,
    category: str | None = None,
) -> list[dict[str, Any]]:
    """Filter tasks by completion status ('completed', 'pending') and category."""
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def create_parser() -> argparse.ArgumentParser:
    """Configure argparse root parser with subcommands 'add', 'list', 'complete', 'delete'."""
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")
