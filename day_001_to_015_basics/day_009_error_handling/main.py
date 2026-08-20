"""Day 009: Robust Error Handling & Custom Exceptions

Reference Implementation: Resilient File & Input Validation Pipeline
Demonstrates custom exception hierarchy, exception chaining (raise ... from),
try/except/else/finally flows, and batch error isolation in Python 3.11+.
"""

from __future__ import annotations

import sys
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


# ---------------------------------------------------------------------------
# Custom Exception Hierarchy
# ---------------------------------------------------------------------------


class PipelineError(Exception):
    """Base exception for all pipeline errors."""


class ValidationError(PipelineError):
    """Base validation failure with field and invalid value metadata."""

    def __init__(self, field: str, message: str, invalid_value: Any = None) -> None:
        super().__init__(f"Validation failed on '{field}': {message}")
        self.field = field
        self.message = message
        self.invalid_value = invalid_value


class MissingFieldError(ValidationError):
    """Raised when a mandatory schema key is absent."""

    def __init__(self, field: str) -> None:
        super().__init__(field, "Mandatory field is missing.", None)


class TypeConstraintError(ValidationError):
    """Raised when a field's value fails type coercion or expected type check."""

    def __init__(self, field: str, expected_type: str, actual_value: Any) -> None:
        actual_type = type(actual_value).__name__
        super().__init__(
            field,
            f"Expected type '{expected_type}', got '{actual_type}' ({actual_value!r}).",
            actual_value,
        )


# ---------------------------------------------------------------------------
# Pipeline Validation Logic
# ---------------------------------------------------------------------------


def validate_user_record(record: dict[str, Any]) -> dict[str, Any]:
    """Validate and normalize a user record according to schema rules.

    Rules:
    - 'id': Required positive integer.
    - 'username': Required non-empty string.
    - 'email': Required string containing '@'.
    - 'age': Required integer between 0 and 120.

    Args:
        record: Raw candidate dictionary.

    Returns:
        Cleaned, normalized user record.

    Raises:
        MissingFieldError: If any mandatory key is missing.
        TypeConstraintError: If a key has an incompatible data type.
        ValidationError: If business boundary constraints are violated.
    """
    if not isinstance(record, dict):
        raise TypeConstraintError("record", "dict", record)

    # 1. Check ID
    if "id" not in record:
        raise MissingFieldError("id")
    try:
        user_id = int(record["id"])
        if user_id <= 0:
            raise ValidationError("id", "User ID must be a positive integer > 0.", record["id"])
    except (ValueError, TypeError) as err:
        raise TypeConstraintError("id", "int", record["id"]) from err

    # 2. Check Username
    if "username" not in record:
        raise MissingFieldError("username")
    if not isinstance(record["username"], str) or not record["username"].strip():
        raise ValidationError("username", "Username cannot be empty or non-string.", record["username"])
    clean_username = record["username"].strip()

    # 3. Check Email
    if "email" not in record:
        raise MissingFieldError("email")
    if not isinstance(record["email"], str) or "@" not in record["email"] or "." not in record["email"]:
        raise ValidationError("email", "Email must be a valid address containing '@' and '.'.", record["email"])
    clean_email = record["email"].strip().lower()

    # 4. Check Age
    if "age" not in record:
        raise MissingFieldError("age")
    try:
        age = int(record["age"])
        if not (0 <= age <= 120):
            raise ValidationError("age", "Age must be between 0 and 120.", record["age"])
    except (ValueError, TypeError) as err:
        raise TypeConstraintError("age", "int", record["age"]) from err

    return {
        "id": user_id,
        "username": clean_username,
        "email": clean_email,
        "age": age,
    }


def process_record_batch(batch: list[dict[str, Any]]) -> dict[str, Any]:
    """Process a batch of records, isolating failures and computing audit statistics.

    Args:
        batch: List of candidate record dictionaries.

    Returns:
        Dictionary containing:
        - "successful": list of validated records
        - "failed": list of {"record": dict, "error": str, "field": str}
        - "total_processed": int
        - "success_rate": float (0.0 to 100.0)
    """
    successful: list[dict[str, Any]] = []
    failed: list[dict[str, Any]] = []

    for record in batch:
        try:
            valid_rec = validate_user_record(record)
        except ValidationError as val_err:
            failed.append({
                "record": record,
                "field": getattr(val_err, "field", "unknown"),
                "error": str(val_err),
            })
        except Exception as unexpected_err:
            failed.append({
                "record": record,
                "field": "unhandled",
                "error": f"Unexpected error: {unexpected_err}",
            })
        else:
            successful.append(valid_rec)

    total = len(batch)
    rate = (len(successful) / total * 100.0) if total > 0 else 0.0

    return {
        "successful": successful,
        "failed": failed,
        "total_processed": total,
        "success_rate": round(rate, 2),
    }


def interactive_cli() -> None:
    """Run an interactive pipeline demo with valid and faulty records."""
    sample_batch = [
        {"id": 1, "username": "ada_lovelace", "email": "ada@computing.org", "age": 36},
        {"id": 2, "username": "alan_turing", "email": "alan@enigma.org", "age": 41},
        {"id": 3, "username": "", "email": "bad_user@test.com", "age": 25},  # Empty username
        {"id": 4, "username": "john_doe", "email": "no_at_sign.com", "age": 30},  # Invalid email
        {"id": -5, "username": "negative_id", "email": "valid@test.com", "age": 20},  # Invalid ID
        {"id": 6, "username": "ancient_one", "email": "old@test.com", "age": 999},  # Age out of bounds
        {"username": "missing_id_user", "email": "test@test.com", "age": 22},  # Missing ID
    ]

    print("\n🛡️ --- 100 Days of Python: Day 009 Resilient Validation Pipeline --- 🛡️\n")
    audit = process_record_batch(sample_batch)

    print(f"Total Processed : {audit['total_processed']}")
    print(f"Successful      : {len(audit['successful'])}")
    print(f"Failed          : {len(audit['failed'])}")
    print(f"Success Rate    : {audit['success_rate']}%\n")

    print("Rejected Records Audit:")
    for idx, f in enumerate(audit["failed"], start=1):
        print(f"  {idx}. [Field: {f['field']}] -> {f['error']}")


if __name__ == "__main__":
    interactive_cli()
