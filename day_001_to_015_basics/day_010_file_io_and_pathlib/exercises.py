"""Day 010: Modern File I/O & Pathlib

Student Exercise Skeleton
Complete the TODO sections below. Use pytest to check your solutions:
    pytest day_001_to_015_basics/day_010_file_io_and_pathlib/test_solution.py -v
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

EXTENSION_CATEGORY_MAP: dict[str, str] = {
    ".png": "Images",
    ".jpg": "Images",
    ".jpeg": "Images",
    ".pdf": "Documents",
    ".txt": "Documents",
    ".md": "Documents",
    ".py": "Code",
    ".json": "Code",
    ".zip": "Archives",
}


def categorize_extension(extension: str) -> str:
    """Determine category folder name from a file extension.

    Requirements:
    - Strip whitespace and lowercase the extension.
    - Look up in EXTENSION_CATEGORY_MAP. If not found, return "Other".
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def scan_directory(dir_path: Path) -> list[dict[str, Any]]:
    """Scan directory and return metadata for all immediate child files.

    Requirements:
    - If not dir_path.exists() or not dir_path.is_dir(): raise ValueError.
    - Iterate over items using dir_path.iterdir().
    - Filter for item.is_file().
    - Build dict: {"name": str, "path": str, "extension": str, "size_bytes": int, "category": str}.
    - Return list of file metadata dictionaries.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def organize_directory(source_dir: Path, dry_run: bool = False) -> dict[str, Any]:
    """Sort and move loose files in source_dir into categorized subfolders.

    Requirements:
    - Call scan_directory(source_dir).
    - For each file, determine dest_dir = source_dir / category.
    - If not dry_run: create dest_dir if not exists, and move file using shutil.move().
    - Return dict with "total_files_processed", "category_counts", "is_dry_run".
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")
