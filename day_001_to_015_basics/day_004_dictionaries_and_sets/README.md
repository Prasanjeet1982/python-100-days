# Day 004: Dictionaries, Sets & Hash Maps

## Learning Objectives
By the end of today's project and exercises, you will be able to:
1. Understand Python hash tables: how dictionaries and sets achieve average $O(1)$ lookup, insertion, and deletion.
2. Master essential dictionary methods: `.get()`, `.setdefault()`, `.pop()`, `.keys()`, `.values()`, `.items()`, and `.update()`.
3. Apply mathematical set theory operations: union (`|`), intersection (`&`), difference (`-`), symmetric difference (`^`), and subset checks (`issubset()`).
4. Build an inverted index data structure to query records by tags and attributes rapidly.
5. Safely handle nested dictionary structures with defensive lookups and validation.

---

## Theory Summary

### 1. Dictionaries (Hash Maps)
Dictionaries store key-value pairs where keys must be **hashable** (immutable types like `str`, `int`, `tuple` containing only immutables):
```python
contact = {
    "name": "Sarah Connor",
    "email": "sarah@cyberdyne.org",
    "tags": {"vip", "engineering", "lead"}
}

# Safe lookup with fallback default:
phone = contact.get("phone", "N/A")

# Add to set within dictionary using setdefault:
contact.setdefault("skills", set()).add("Python")
```

### 2. Set Operations
Sets store unique, unordered elements:
```python
backend_team = {"Python", "PostgreSQL", "Docker", "AWS"}
frontend_team = {"TypeScript", "React", "Docker", "CSS"}

# Intersection: Shared technologies
shared_tech = backend_team & frontend_team  # {'Docker'}

# Difference: Tech unique to backend
unique_backend = backend_team - frontend_team  # {'Python', 'PostgreSQL', 'AWS'}
```

---

## Daily Project: Contact Book & Relationship Tagging Engine

Build a contact management database that supports adding/updating contacts, managing custom tag sets, finding common tags between contacts, and querying contacts via an inverted tag index.

### Project Requirements:
1. `add_or_update_contact(...) -> dict[str, Any]`: Store or update contact details with normalized lowercase email as unique key.
2. `find_common_tags(contact_a: dict[str, Any], contact_b: dict[str, Any]) -> set[str]`: Return set of shared tags.
3. `build_inverted_tag_index(contacts: dict[str, dict[str, Any]]) -> dict[str, set[str]]`: Map each tag to a set of contact emails possessing that tag.
4. `query_contacts_by_all_tags(contacts: dict[str, dict[str, Any]], required_tags: set[str]) -> list[dict[str, Any]]`: Find all contacts that have ALL specified tags (set intersection query).

---

## Getting Started

1. Open `exercises.py` and solve the `TODO` challenges.
2. Run tests to verify your implementation:
   ```bash
   pytest day_001_to_015_basics/day_004_dictionaries_and_sets/test_solution.py -v
   ```
3. Run the reference solution:
   ```bash
   python day_001_to_015_basics/day_004_dictionaries_and_sets/main.py
   ```
