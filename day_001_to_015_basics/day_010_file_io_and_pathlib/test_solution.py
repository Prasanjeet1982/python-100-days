"""Day 010 Test Suite: Modern File I/O & Pathlib

Tests reference implementation (main.py) and verifies extension categorization,
directory scanning, dry run simulation, and file organization.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from day_001_to_015_basics.day_010_file_io_and_pathlib import main as ref_solution

try:
    from day_001_to_015_basics.day_010_file_io_and_pathlib import exercises as student_solution
except ImportError:
    student_solution = None  # type: ignore


# ---------------------------------------------------------------------------
# Extension Categorization Tests
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("ext", "expected_category"),
    [
        (".PNG", "Images"),
        (".jpg", "Images"),
        (".pdf", "Documents"),
        (".py", "Code"),
        (".zip", "Archives"),
        (".mp4", "Media"),
        (".unknown_ext", "Other"),
    ],
)
def test_categorize_extension(ext: str, expected_category: str) -> None:
    """Verify file extensions are classified correctly into categories."""
    assert ref_solution.categorize_extension(ext) == expected_category


# ---------------------------------------------------------------------------
# Directory Scanning & Organization Tests
# ---------------------------------------------------------------------------


def test_scan_directory(tmp_path: Path) -> None:
    """Test scanning a temporary directory containing files and subdirectories."""
    # Create test files
    (tmp_path / "file1.txt").write_text("hello", encoding="utf-8")
    (tmp_path / "photo.png").write_bytes(b"\x89PNG\r\n\x1a\n")
    subdir = tmp_path / "subfolder"
    subdir.mkdir()
    (subdir / "nested.txt").write_text("nested", encoding="utf-8")

    scanned = ref_solution.scan_directory(tmp_path)

    # Should only scan the 2 root files, ignoring subfolder
    assert len(scanned) == 2
    names = {f["name"] for f in scanned}
    assert names == {"file1.txt", "photo.png"}


def test_organize_directory_dry_run(tmp_path: Path) -> None:
    """Verify dry_run calculates counts without moving physical files."""
    (tmp_path / "test.py").write_text("print()", encoding="utf-8")
    (tmp_path / "doc.pdf").write_text("content", encoding="utf-8")

    report = ref_solution.organize_directory(tmp_path, dry_run=True)

    assert report["total_files_processed"] == 2
    assert report["category_counts"]["Code"] == 1
    assert report["category_counts"]["Documents"] == 1
    assert report["is_dry_run"] is True

    # Files must still remain in root
    assert (tmp_path / "test.py").exists()
    assert (tmp_path / "doc.pdf").exists()


def test_organize_directory_execution(tmp_path: Path) -> None:
    """Verify physical organization moves files into appropriate category folders."""
    (tmp_path / "script.py").write_text("print()", encoding="utf-8")
    (tmp_path / "image.png").write_text("img", encoding="utf-8")

    report = ref_solution.organize_directory(tmp_path, dry_run=False)

    assert report["total_files_processed"] == 2
    assert (tmp_path / "Code" / "script.py").exists()
    assert (tmp_path / "Images" / "image.png").exists()
    assert not (tmp_path / "script.py").exists()
