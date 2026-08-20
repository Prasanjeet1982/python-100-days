# Day 013: Command-Line Interfaces with Argparse

## Learning Objectives
By the end of today's project and exercises, you will be able to:
1. Build robust command-line tools using Python's standard library **`argparse`** module.
2. Structure multi-action CLI applications using **subparsers** (`add`, `list`, `complete`, `delete`).
3. Handle positional arguments, optional flags, type coercion, default values, and choices constraints.
4. Manage persistent local state using structured JSON file storage.
5. Provide automatic help documentation (`--help`), informative error feedback, and proper POSIX exit codes.

---

## Theory Summary

### 1. The `argparse` Architecture
```python
import argparse

parser = argparse.ArgumentParser(description="Task Manager CLI")
subparsers = parser.add_subparsers(dest="command", required=True)

# Subcommand: add
add_parser = subparsers.add_parser("add", help="Add a new task")
add_parser.add_argument("title", type=str, help="Task title")
add_parser.add_argument("--priority", choices=["low", "med", "high"], default="med")

args = parser.parse_args()
```

---

## Daily Project: Production CLI Task & Todo Management Tool

Build a complete command-line task management application that persists tasks to a local JSON file, supports adding tasks with priorities and categories, filtering and listing tasks, marking tasks complete, and deleting tasks.

### Project Requirements:
1. `create_parser() -> argparse.ArgumentParser`: Configure root parser and subparsers for `add`, `list`, `complete`, and `delete`.
2. `add_task(tasks: list[dict], title: str, priority: str = "med", category: str = "General") -> dict`: Add task with auto-increment ID and ISO timestamp.
3. `complete_task(tasks: list[dict], task_id: int) -> bool`: Mark task status as completed.
4. `delete_task(tasks: list[dict], task_id: int) -> bool`: Remove task from task list.
5. `filter_tasks(tasks: list[dict], status: str | None = None, category: str | None = None) -> list[dict]`: Query tasks by criteria.

---

## Getting Started

1. Open `exercises.py` and solve the `TODO` challenges.
2. Run tests to verify your implementation:
   ```bash
   pytest day_001_to_015_basics/day_013_cli_argparse/test_solution.py -v
   ```
3. Run the reference CLI tool:
   ```bash
   python day_001_to_015_basics/day_013_cli_argparse/main.py --help
   ```
