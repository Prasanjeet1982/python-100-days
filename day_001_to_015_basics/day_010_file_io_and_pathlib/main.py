"""Day 010: Modern File I/O & Pathlib

Reference Implementation: Automated Desktop Workspace File Organizer
Demonstrates pathlib.Path operations, file metadata inspection,
safe directory creation, file moving, and audit reporting in Python 3.11+.
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

EXTENSION_CATEGORY_MAP: dict[str, str] = {
    # Images
    ".png": "Images",
    ".jpg": "Images",
    ".jpeg": "Images",
    ".gif": "Images",
    ".svg": "Images",
    ".webp": "Images",
    # Documents
    ".pdf": "Documents",
    ".docx": "Documents",
    ".doc": "Documents",
    ".txt": "Documents",
    ".md": "Documents",
    ".xlsx": "Documents",
    ".csv": "Documents",
    # Code & Configs
    ".py": "Code",
    ".js": "Code",
    ".ts": "Code",
    ".html": "Code",
    ".css": "Code",
    ".json": "Code",
    ".yaml": "Code",
    ".yml": "Code",
    # Archives
    ".zip": "Archives",
    ".tar": "Archives",
    ".gz": "Archives",
    ".rar": "Archives",
    ".7z": "Archives",
    # Audio & Video
    ".mp3": "Media",
    ".mp4": "Media",
    ".wav": "Media",
    ".mov": "Media",
}


def categorize_extension(extension: str) -> str:
    """Determine category directory name from a file extension.

    Args:
        extension: Extension string including leading dot (e.g. '.png').

    Returns:
        Category folder name (e.g. 'Images', 'Documents', or 'Other').
    """
    clean_ext = extension.strip().lower()
    return EXTENSION_CATEGORY_MAP.get(clean_ext, "Other")


def scan_directory(dir_path: Path) -> list[dict[str, Any]]:
    """Scan a target directory and return metadata for all immediate child files.

    Args:
        dir_path: Target directory Path object.

    Returns:
        List of dictionaries with file metadata (name, path, size_bytes, category).

    Raises:
        ValueError: If dir_path is not an existing directory.
    """
    if not dir_path.exists() or not dir_path.is_dir():
        raise ValueError(f"Target path '{dir_path}' is not an existing directory.")

    file_entries: list[dict[str, Any]] = []

    for item in dir_path.iterdir():
        # Only process regular files, skip directories
        if item.is_file():
            category = categorize_extension(item.suffix)
            file_entries.append({
                "name": item.name,
                "path": str(item.resolve()),
                "extension": item.suffix.lower(),
                "size_bytes": item.stat().st_size,
                "category": category,
            })

    return file_entries


def organize_directory(source_dir: Path, dry_run: bool = False) -> dict[str, Any]:
    """Sort and move loose files in source_dir into categorized subfolders.

    Args:
        source_dir: Target folder to organize.
        dry_run: If True, simulate actions without performing filesystem writes/moves.

    Returns:
        Summary dictionary of moved files and category distributions.
    """
    files = scan_directory(source_dir)
    moved_count = 0
    category_counts: dict[str, int] = {}
    actions_log: list[str] = []

    for file_info in files:
        file_path = Path(file_info["path"])
        category = file_info["category"]

        dest_dir = source_dir / category
        dest_file_path = dest_dir / file_info["name"]

        if not dry_run:
            dest_dir.mkdir(parents=True, exist_ok=True)
            # Avoid overwriting destination if identical path
            if file_path != dest_file_path:
                shutil.move(str(file_path), str(dest_file_path))

        moved_count += 1
        category_counts[category] = category_counts.get(category, 0) + 1
        actions_log.append(f"Moved '{file_info['name']}' -> '{category}/'")

    return {
        "source_directory": str(source_dir.resolve()),
        "total_files_processed": moved_count,
        "category_counts": category_counts,
        "is_dry_run": dry_run,
        "actions_log": actions_log,
    }


def interactive_cli() -> None:
    """Run an interactive workspace cleanup demo."""
    demo_dir = Path("./temp_demo_workspace")
    demo_dir.mkdir(parents=True, exist_ok=True)

    # Create dummy files for demonstration
    (demo_dir / "report.pdf").write_text("dummy pdf", encoding="utf-8")
    (demo_dir / "photo.png").write_text("dummy png", encoding="utf-8")
    (demo_dir / "script.py").write_text("print('hi')", encoding="utf-8")
    (demo_dir / "archive.zip").write_text("dummy zip", encoding="utf-8")

    print("\n📁 --- 100 Days of Python: Day 010 Workspace File Organizer --- 📁\n")
    print(f"Organizing demo workspace: {demo_dir.resolve()}")

    report = organize_directory(demo_dir, dry_run=False)
    print(f"Total files moved: {report['total_files_processed']}")
    print(f"Categories: {report['category_counts']}")

    # Clean up demo dir
    shutil.rmtree(demo_dir)
    print("Demo directory cleaned up successfully.\n")


if __name__ == "__main__":
    interactive_cli()
