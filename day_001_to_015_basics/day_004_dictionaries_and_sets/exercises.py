"""Day 004: Dictionaries, Sets & Hash Maps

Student Exercise Skeleton
Complete the TODO sections below. Use pytest to check your solutions:
    pytest day_001_to_015_basics/day_004_dictionaries_and_sets/test_solution.py -v
"""

from __future__ import annotations

from typing import Any


def normalize_tags(tags: set[str] | list[str] | tuple[str, ...]) -> set[str]:
    """Normalize tags into a clean set of lowercase strings stripped of whitespace.

    Requirements:
    - Strip whitespace from each tag.
    - Convert each tag to lowercase.
    - Ignore empty strings.
    - Return a set of unique normalized tags.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def add_or_update_contact(
    contacts: dict[str, dict[str, Any]],
    name: str,
    email: str,
    phone: str = "",
    tags: set[str] | list[str] | None = None,
) -> dict[str, Any]:
    """Add a new contact or update existing contact in the contacts database.

    Requirements:
    - Strip whitespace from name and email. Convert email to lowercase.
    - If name is empty: raise ValueError("Contact name cannot be empty.")
    - If email is empty or does not contain '@': raise ValueError("A valid email address containing '@' is required.")
    - Normalize tags using normalize_tags().
    - If email exists in contacts:
      - Merge existing tags with new tags (using set union |).
      - Update name and phone (if provided).
    - If email does not exist:
      - Store new entry: {"name": clean_name, "email": clean_email, "phone": phone.strip(), "tags": tag_set}
    - Return the updated or created contact dictionary.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def find_common_tags(contact_a: dict[str, Any], contact_b: dict[str, Any]) -> set[str]:
    """Find the intersection of tags shared between two contact records.

    Requirements:
    - Get tags from contact_a and contact_b as sets.
    - Return their set intersection (tags_a & tags_b).
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def build_inverted_tag_index(contacts: dict[str, dict[str, Any]]) -> dict[str, set[str]]:
    """Build an inverted index mapping each tag to a set of contact emails.

    Requirements:
    - Iterate through contacts dictionary.
    - For each tag in contact's tags set:
      - Add email to the set corresponding to that tag.
    - Return the inverted index dict[str, set[str]].
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def query_contacts_by_all_tags(
    contacts: dict[str, dict[str, Any]],
    required_tags: set[str] | list[str],
) -> list[dict[str, Any]]:
    """Find all contacts that possess ALL required tags (subset / intersection logic).

    Requirements:
    - Normalize required_tags.
    - If required_tags is empty, return all contacts as a list.
    - Return list of contacts where required_tags is a subset of contact["tags"].
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")
