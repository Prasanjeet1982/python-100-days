"""Day 004: Dictionaries, Sets & Hash Maps

Reference Implementation: Contact Book & Relationship Tagging Engine
Demonstrates dictionary hashing, set algebra (union, intersection, difference),
inverted indexes, and data retrieval in Python 3.11+.
"""

from __future__ import annotations

import sys
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def normalize_tags(tags: set[str] | list[str] | tuple[str, ...]) -> set[str]:
    """Normalize tags into a clean set of lowercase strings stripped of whitespace.

    Args:
        tags: Iterable of raw tag strings.

    Returns:
        Set of clean, unique lowercase tag strings.
    """
    return {t.strip().lower() for t in tags if t.strip()}


def add_or_update_contact(
    contacts: dict[str, dict[str, Any]],
    name: str,
    email: str,
    phone: str = "",
    tags: set[str] | list[str] | None = None,
) -> dict[str, Any]:
    """Add a new contact or update existing contact in the contacts database.

    Args:
        contacts: The master contacts dictionary keyed by lowercase email.
        name: Full name of the contact.
        email: Contact email address (unique identifier).
        phone: Optional phone number.
        tags: Optional set or list of relationship/skill tags.

    Returns:
        The newly created or updated contact dictionary.

    Raises:
        ValueError: If name or email is empty or invalid.
    """
    clean_name = name.strip()
    clean_email = email.strip().lower()

    if not clean_name:
        raise ValueError("Contact name cannot be empty.")
    if not clean_email or "@" not in clean_email:
        raise ValueError("A valid email address containing '@' is required.")

    tag_set = normalize_tags(tags or set())

    # If contact exists, merge tags
    if clean_email in contacts:
        existing_tags = contacts[clean_email].get("tags", set())
        merged_tags = existing_tags | tag_set
        contacts[clean_email].update({
            "name": clean_name,
            "phone": phone.strip() or contacts[clean_email].get("phone", ""),
            "tags": merged_tags,
        })
    else:
        contacts[clean_email] = {
            "name": clean_name,
            "email": clean_email,
            "phone": phone.strip(),
            "tags": tag_set,
        }

    return contacts[clean_email]


def find_common_tags(contact_a: dict[str, Any], contact_b: dict[str, Any]) -> set[str]:
    """Find the intersection of tags shared between two contact records.

    Args:
        contact_a: First contact dictionary.
        contact_b: Second contact dictionary.

    Returns:
        Set containing tags present in both contacts.
    """
    tags_a = set(contact_a.get("tags", set()))
    tags_b = set(contact_b.get("tags", set()))
    return tags_a & tags_b


def find_unique_tags(contact_a: dict[str, Any], contact_b: dict[str, Any]) -> set[str]:
    """Find tags that contact_a has which contact_b does NOT have (set difference).

    Args:
        contact_a: Base contact dictionary.
        contact_b: Comparison contact dictionary.

    Returns:
        Set of tags unique to contact_a.
    """
    tags_a = set(contact_a.get("tags", set()))
    tags_b = set(contact_b.get("tags", set()))
    return tags_a - tags_b


def build_inverted_tag_index(contacts: dict[str, dict[str, Any]]) -> dict[str, set[str]]:
    """Build an inverted index mapping each tag to a set of contact emails.

    Args:
        contacts: Dictionary of contact records keyed by email.

    Returns:
        Dictionary mapping tag string -> set of email addresses.
    """
    index: dict[str, set[str]] = {}

    for email, record in contacts.items():
        for tag in record.get("tags", set()):
            index.setdefault(tag, set()).add(email)

    return index


def query_contacts_by_all_tags(
    contacts: dict[str, dict[str, Any]],
    required_tags: set[str] | list[str],
) -> list[dict[str, Any]]:
    """Find all contacts that possess ALL required tags (subset / intersection logic).

    Args:
        contacts: Master contacts dictionary.
        required_tags: Set or list of tags that all returned contacts must have.

    Returns:
        List of matching contact dictionaries.
    """
    req_set = normalize_tags(required_tags)
    if not req_set:
        return list(contacts.values())

    matches: list[dict[str, Any]] = []
    for contact in contacts.values():
        contact_tags = contact.get("tags", set())
        if req_set.issubset(contact_tags):
            matches.append(contact)

    return matches


def format_contact_card(contact: dict[str, Any]) -> str:
    """Render a single contact as a formatted card."""
    tags_str = ", ".join(sorted(contact.get("tags", set()))) or "None"
    return (
        f"• {contact.get('name', 'Unknown')} <{contact.get('email')}> "
        f"| Phone: {contact.get('phone') or 'N/A'} | Tags: [{tags_str}]"
    )


def interactive_cli() -> None:
    """Run an interactive CLI session demonstrating contact management."""
    print("\n📇 --- 100 Days of Python: Day 004 Contact & Tagging Engine --- 📇\n")
    db: dict[str, dict[str, Any]] = {}

    # Seed demo contacts
    add_or_update_contact(db, "Linus Torvalds", "linus@kernel.org", "555-0101", {"c", "linux", "git", "os"})
    add_or_update_contact(db, "Guido van Rossum", "guido@python.org", "555-0102", {"python", "core", "bdd", "os"})
    add_or_update_contact(db, "Ada Lovelace", "ada@history.org", "555-0103", {"algorithms", "math", "core"})

    print("Initial Seed Contacts:")
    for contact in db.values():
        print(f"  {format_contact_card(contact)}")

    index = build_inverted_tag_index(db)
    print("\nInverted Tag Index Summary:")
    for tag, emails in sorted(index.items()):
        print(f"  Tag '{tag}': {len(emails)} contact(s) -> {', '.join(emails)}")

    print("\nQuerying contacts with tag 'os':")
    os_contacts = query_contacts_by_all_tags(db, {"os"})
    for c in os_contacts:
        print(f"  {format_contact_card(c)}")


if __name__ == "__main__":
    interactive_cli()
