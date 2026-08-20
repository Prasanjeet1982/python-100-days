"""Day 013 Test Suite: Command-Line Interfaces with Argparse

Tests reference implementation (main.py) and verifies subparser configuration,
flag parsing, task additions, completions, deletions, and filtering.
"""

from __future__ import annotations

import pytest

from day_001_to_015_basics.day_013_cli_argparse import main as ref_solution

try:
    from day_001_to_015_basics.day_013_cli_argparse import exercises as student_solution
except ImportError:
    student_solution = None  # type: ignore


# ---------------------------------------------------------------------------
# Business Logic & CRUD Tests
# ---------------------------------------------------------------------------


def test_add_task_generates_id() -> None:
    """Verify adding tasks increments IDs and sets defaults."""
    tasks: list[dict] = []
    t1 = ref_solution.add_task(tasks, "Build Parser", priority="high", category="Code")
    t2 = ref_solution.add_task(tasks, "Write Tests", priority="med", category="QA")

    assert t1["id"] == 1
    assert t1["title"] == "Build Parser"
    assert t1["priority"] == "high"
    assert t1["category"] == "Code"
    assert t1["completed"] is False

    assert t2["id"] == 2
    assert len(tasks) == 2


def test_complete_and_delete_task() -> None:
    """Verify completing and deleting tasks by ID."""
    tasks: list[dict] = []
    t1 = ref_solution.add_task(tasks, "Task A")
    t2 = ref_solution.add_task(tasks, "Task B")

    # Complete Task 1
    assert ref_solution.complete_task(tasks, 1) is True
    assert tasks[0]["completed"] is True
    assert ref_solution.complete_task(tasks, 999) is False  # Non-existent

    # Delete Task 2
    assert ref_solution.delete_task(tasks, 2) is True
    assert len(tasks) == 1
    assert ref_solution.delete_task(tasks, 999) is False


def test_filter_tasks() -> None:
    """Verify task filtering by status and category."""
    tasks: list[dict] = [
        {"id": 1, "title": "T1", "completed": True, "category": "Dev"},
        {"id": 2, "title": "T2", "completed": False, "category": "Dev"},
        {"id": 3, "title": "T3", "completed": False, "category": "Ops"},
    ]

    pending = ref_solution.filter_tasks(tasks, status="pending")
    assert len(pending) == 2

    dev_pending = ref_solution.filter_tasks(tasks, status="pending", category="Dev")
    assert len(dev_pending) == 1
    assert dev_pending[0]["id"] == 2


# ---------------------------------------------------------------------------
# Argparse CLI Parser Tests
# ---------------------------------------------------------------------------


def test_parser_add_subcommand() -> None:
    """Test parsing the 'add' subcommand arguments."""
    parser = ref_solution.create_parser()
    args = parser.parse_args(["add", "Refactor Code", "-p", "high", "-c", "Architecture"])

    assert args.command == "add"
    assert args.title == "Refactor Code"
    assert args.priority == "high"
    assert args.category == "Architecture"


def test_parser_complete_and_delete() -> None:
    """Test parsing 'complete' and 'delete' subcommands with ID arguments."""
    parser = ref_solution.create_parser()
    args_comp = parser.parse_args(["complete", "42"])
    assert args_comp.command == "complete"
    assert args_comp.id == 42

    args_del = parser.parse_args(["delete", "15"])
    assert args_del.command == "delete"
    assert args_del.id == 15
