"""Day 004 Test Suite: Dictionaries, Sets & Hash Maps

Tests reference implementation (main.py) and verifies contact dictionary CRUD,
set operations, inverted indexing, and tag query filters.
"""

from __future__ import annotations

import pytest

from day_001_to_015_basics.day_004_dictionaries_and_sets import main as ref_solution

try:
    from day_001_to_015_basics.day_004_dictionaries_and_sets import exercises as student_solution
except ImportError:
    student_solution = None  # type: ignore


# ---------------------------------------------------------------------------
# Tag Normalization Tests
# ---------------------------------------------------------------------------


def test_normalize_tags() -> None:
    """Verify tags are trimmed, lowercased, and deduplicated."""
    raw = [" Python ", "python", "AI", "  ML  ", ""]
    expected = {"python", "ai", "ml"}
    assert ref_solution.normalize_tags(raw) == expected


# ---------------------------------------------------------------------------
# Contact Management Tests
# ---------------------------------------------------------------------------


def test_add_contact_success() -> None:
    """Test adding a brand new contact into empty database."""
    db: dict = {}
    contact = ref_solution.add_or_update_contact(
        contacts=db,
        name="Alice Smith",
        email="Alice@Example.com",
        phone="123-456",
        tags={"dev", "python"},
    )

    assert "alice@example.com" in db
    assert contact["name"] == "Alice Smith"
    assert contact["email"] == "alice@example.com"
    assert contact["tags"] == {"dev", "python"}


def test_update_contact_merges_tags() -> None:
    """Test updating existing contact preserves and merges new tags."""
    db: dict = {}
    ref_solution.add_or_update_contact(db, "Bob", "bob@example.com", tags={"junior", "python"})
    updated = ref_solution.add_or_update_contact(
        db, "Bob Roberts", "bob@example.com", phone="999-000", tags={"lead", "python"}
    )

    assert updated["name"] == "Bob Roberts"
    assert updated["phone"] == "999-000"
    assert updated["tags"] == {"junior", "python", "lead"}


def test_add_contact_invalid_inputs_raise() -> None:
    """Verify empty name or invalid email raises ValueError."""
    db: dict = {}
    with pytest.raises(ValueError, match="name cannot be empty"):
        ref_solution.add_or_update_contact(db, "   ", "valid@test.com")

    with pytest.raises(ValueError, match="valid email"):
        ref_solution.add_or_update_contact(db, "John", "invalid-email")


# ---------------------------------------------------------------------------
# Set Operations & Inverted Index Tests
# ---------------------------------------------------------------------------


def test_find_common_and_unique_tags() -> None:
    """Test set intersection and set difference helpers."""
    c1 = {"tags": {"python", "fastapi", "docker"}}
    c2 = {"tags": {"python", "react", "docker"}}

    common = ref_solution.find_common_tags(c1, c2)
    assert common == {"python", "docker"}

    unique_c1 = ref_solution.find_unique_tags(c1, c2)
    assert unique_c1 == {"fastapi"}


def test_build_inverted_tag_index() -> None:
    """Test inverted index construction across multiple contacts."""
    db = {
        "c1@test.com": {"tags": {"python", "backend"}},
        "c2@test.com": {"tags": {"python", "frontend"}},
        "c3@test.com": {"tags": {"backend"}},
    }
    index = ref_solution.build_inverted_tag_index(db)

    assert index["python"] == {"c1@test.com", "c2@test.com"}
    assert index["backend"] == {"c1@test.com", "c3@test.com"}
    assert index["frontend"] == {"c2@test.com"}


def test_query_contacts_by_all_tags() -> None:
    """Test subset filtering for contacts meeting all required tags."""
    db = {
        "c1@test.com": {"name": "C1", "tags": {"python", "aws", "docker"}},
        "c2@test.com": {"name": "C2", "tags": {"python", "gcp"}},
        "c3@test.com": {"name": "C3", "tags": {"python", "aws"}},
    }

    # Match both python and aws
    results = ref_solution.query_contacts_by_all_tags(db, {"python", "aws"})
    result_names = {c["name"] for c in results}
    assert result_names == {"C1", "C3"}

    # Match empty requirements returns all
    all_results = ref_solution.query_contacts_by_all_tags(db, set())
    assert len(all_results) == 3
