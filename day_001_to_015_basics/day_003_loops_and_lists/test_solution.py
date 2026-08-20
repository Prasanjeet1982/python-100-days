"""Day 003 Test Suite: Loops, Iterators & List Sequences

Tests reference implementation (main.py) and verifies password generation,
entropy calculations, character pool constraints, and security audits.
"""

from __future__ import annotations

import pytest

from day_001_to_015_basics.day_003_loops_and_lists import main as ref_solution

try:
    from day_001_to_015_basics.day_003_loops_and_lists import exercises as student_solution
except ImportError:
    student_solution = None  # type: ignore

# ---------------------------------------------------------------------------
# Entropy Calculation Tests
# ---------------------------------------------------------------------------


def test_calculate_entropy_empty() -> None:
    """Verify empty string returns 0.0 entropy."""
    assert ref_solution.calculate_entropy("") == 0.0


def test_calculate_entropy_digits_only() -> None:
    """Test entropy of a 10-digit numeric PIN (pool size = 10)."""
    # 10 * log2(10) ≈ 33.22 bits
    entropy = ref_solution.calculate_entropy("1234567890")
    assert entropy == pytest.approx(33.22, rel=1e-2)


def test_calculate_entropy_complex_password() -> None:
    """Test entropy of a 16-character full charset password (pool size = 94 approx)."""
    # Pool: 26 + 26 + 10 + 32 = 94. 16 * log2(94) ≈ 104.87 bits
    entropy = ref_solution.calculate_entropy("A1b!C2d@E3f#G4h$")
    assert entropy > 100.0


# ---------------------------------------------------------------------------
# Password Generation Tests
# ---------------------------------------------------------------------------


def test_generate_secure_password_length_and_constraints() -> None:
    """Verify generated password meets requested length and minimum character counts."""
    pwd = ref_solution.generate_secure_password(
        length=20,
        min_uppercase=3,
        min_lowercase=4,
        min_digits=3,
        min_special=3,
    )

    assert len(pwd) == 20

    upper_count = sum(1 for c in pwd if c in ref_solution.UPPERCASE_CHARS)
    lower_count = sum(1 for c in pwd if c in ref_solution.LOWERCASE_CHARS)
    digit_count = sum(1 for c in pwd if c in ref_solution.DIGIT_CHARS)
    special_count = sum(1 for c in pwd if c in ref_solution.SPECIAL_CHARS)

    assert upper_count >= 3, f"Expected >= 3 uppercase, got {upper_count}"
    assert lower_count >= 4, f"Expected >= 4 lowercase, got {lower_count}"
    assert digit_count >= 3, f"Expected >= 3 digits, got {digit_count}"
    assert special_count >= 3, f"Expected >= 3 special chars, got {special_count}"


def test_generate_secure_password_length_too_small_raises() -> None:
    """Verify that requesting length smaller than required minimums raises ValueError."""
    with pytest.raises(ValueError, match="smaller than sum of minimum requirements"):
        ref_solution.generate_secure_password(
            length=5,
            min_uppercase=2,
            min_lowercase=2,
            min_digits=2,
            min_special=2,  # sum = 8 > length 5
        )


def test_generate_secure_password_negative_counts_raises() -> None:
    """Verify negative character requirements raise ValueError."""
    with pytest.raises(ValueError, match="cannot be negative"):
        ref_solution.generate_secure_password(length=16, min_uppercase=-1)


# ---------------------------------------------------------------------------
# Password Audit Tests
# ---------------------------------------------------------------------------


def test_audit_password_strength_strong() -> None:
    """Test audit output on a high-entropy, compliant password."""
    audit = ref_solution.audit_password_strength("K9#mQ!8zP$2vL@7w")

    assert audit["length"] == 16
    assert audit["score"] == 100
    assert audit["tier"] in ("Military-Grade / Very Strong", "Strong")
    assert audit["has_lowercase"] is True
    assert audit["has_uppercase"] is True
    assert audit["has_digits"] is True
    assert audit["has_special"] is True
    assert len(audit["suggestions"]) == 0


def test_audit_password_strength_weak() -> None:
    """Test audit output on a short, simple password."""
    audit = ref_solution.audit_password_strength("secret")

    assert audit["length"] == 6
    assert audit["tier"] == "Weak"
    assert audit["has_lowercase"] is True
    assert audit["has_uppercase"] is False
    assert audit["has_digits"] is False
    assert audit["has_special"] is False
    assert len(audit["suggestions"]) >= 3
