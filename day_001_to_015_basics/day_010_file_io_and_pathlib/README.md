# Day 010: Modern File I/O & Pathlib

## Learning Objectives
By the end of today's project and exercises, you will be able to:
1. Master Python's modern object-oriented filesystem library: **`pathlib.Path`**.
2. Read and write text and binary files safely using context managers (`with open(...)`).
3. Traverse directories recursively (`.glob()`, `.rglob()`, `.iterdir()`).
4. Inspect file metadata (file size, extension, existence, directory vs file).
5. Build an automated desktop workspace organizer that categorizes files by file extension.

---

## Theory Summary

### 1. `pathlib.Path` Over `os.path`
`pathlib` provides an intuitive, object-oriented API for path operations:
```python
from pathlib import Path

# Path concatenation using the slash operator '/'
base_dir = Path.home() / "Documents" / "Projects"
base_dir.mkdir(parents=True, exist_ok=True)

# Safe reading and writing:
config_file = base_dir / "settings.json"
config_file.write_text('{"theme": "dark"}', encoding="utf-8")
content = config_file.read_text(encoding="utf-8")
```

---

## Daily Project: Automated Desktop Workspace File Organizer

Build a file organization utility that inspects a target directory, categorizes loose files into dedicated subdirectories based on their file extension (e.g. `Images`, `Documents`, `Code`, `Archives`, `Media`), and generates a migration log.

### Project Requirements:
1. `categorize_extension(extension: str) -> str`: Map extensions (e.g., `.png` -> `"Images"`, `.pdf` -> `"Documents"`, `.py` -> `"Code"`, `.zip` -> `"Archives"`, etc.).
2. `scan_directory(dir_path: Path) -> list[dict[str, Any]]`: Gather file metadata for all direct child files (name, size_bytes, category).
3. `organize_directory(source_dir: Path, dry_run: bool = False) -> dict[str, Any]`: Move files into category subdirectories, returning audit counts.

---

## Getting Started

1. Open `exercises.py` and solve the `TODO` challenges.
2. Run tests to verify your implementation:
   ```bash
   pytest day_001_to_015_basics/day_010_file_io_and_pathlib/test_solution.py -v
   ```
3. Run the reference solution:
   ```bash
   python day_001_to_015_basics/day_010_file_io_and_pathlib/main.py
   ```
