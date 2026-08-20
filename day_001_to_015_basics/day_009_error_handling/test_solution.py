"""Day 009 Test Suite: Robust Error Handling & Custom Exceptions

Tests reference implementation (main.py) and verifies custom exception hierarchies,
boundary checks, exception chaining, and batch pipeline isolation.
"""

from __future__ import annotations

import pytest

from day_001_to_015_basics.day_009_error_handling import main as ref_solution

try:
    from day_001_to_015_basics.day_009_error_handling import exercises as student_solution
except ImportError:
    student_solution = None  # type: ignore


# ---------------------------------------------------------------------------
# Exception Hierarchy Tests
# ---------------------------------------------------------------------------


def test_custom_exception_inheritance() -> None:
    """Verify custom exceptions properly inherit from base classes."""
    assert issubclass(ref_solution.PipelineError, Exception)
    assert issubclass(ref_solution.ValidationError, ref_solution.PipelineError)
    assert issubclass(ref_solution.MissingFieldError, ref_solution.ValidationError)
    assert issubclass(ref_solution.TypeConstraintError, ref_solution.ValidationError)


# ---------------------------------------------------------------------------
# Record Validation Tests
# ---------------------------------------------------------------------------


def test_validate_user_record_success() -> None:
    """Test valid record normalization."""
    valid_raw = {
        "id": "42",  # String int coercion
        "username": "  GraceHopper  ",
        "email": "Grace@Navy.Mil",
        "age": "85",
    }
    normalized = ref_solution.validate_user_record(valid_raw)

    assert normalized["id"] == 42
    assert normalized["username"] == "GraceHopper"
    assert normalized["email"] == "grace@navy.mil"
    assert normalized["age"] == 85


def test_validate_missing_field_raises() -> None:
    """Verify missing field raises MissingFieldError with field name."""
    record = {"id": 1, "username": "alex", "age": 30}  # Missing email
    with pytest.raises(ref_solution.MissingFieldError) as exc_info:
        ref_solution.validate_user_record(record)
    assert exc_info.value.field == "email"


def test_validate_type_constraint_raises() -> None:
    """Verify non-convertible type raises TypeConstraintError."""
    record = {"id": "NOT_AN_INT", "username": "alex", "email": "a@b.com", "age": 30}
    with pytest.raises(ref_solution.TypeConstraintError) as exc_info:
        ref_solution.validate_user_record(record)
    assert exc_info.value.field == "id"


def test_validate_business_rule_bounds_raise() -> None:
    """Verify out-of-bound age and negative IDs raise ValidationError."""
    record_age = {"id": 1, "username": "alex", "email": "a@b.com", "age": 150}
    with pytest.raises(ref_solution.ValidationError, match="Age must be between"):
        ref_solution.validate_user_record(record_age)

    record_id = {"id": -10, "username": "alex", "email": "a@b.com", "age": 25}
    with pytest.raises(ref_solution.ValidationError, match="positive integer"):
        ref_solution.validate_user_record(record_id)


# ---------------------------------------------------------------------------
# Batch Processing Tests
# ---------------------------------------------------------------------------


def test_process_record_batch() -> None:
    """Test processing mixed batch with success rate and error reporting."""
    batch = [
        {"id": 1, "username": "u1", "email": "u1@test.com", "age": 20},  # Valid
        {"id": 2, "username": "u2", "email": "u2@test.com", "age": 30},  # Valid
        {"id": 3, "username": "", "email": "u3@test.com", "age": 40},    # Invalid username
        {"id": -4, "username": "u4", "email": "u4@test.com", "age": 50},  # Invalid ID
    ]

    audit = ref_solution.process_record_batch(batch)

    assert audit["total_processed"] == 4
    assert len(audit["successful"]) == 2
    assert len(audit["failed"]) == 2
    assert audit["success_rate"] == 50.0
    assert {f["field"] for f in audit["failed"]} == {"username", "id"}
