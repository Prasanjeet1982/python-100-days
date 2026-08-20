"""Day 003: Loops, Iterators & List Sequences

Student Exercise Skeleton
Complete the TODO sections below. Use pytest to check your solutions:
    pytest day_001_to_015_basics/day_003_loops_and_lists/test_solution.py -v
"""

from __future__ import annotations

import math
import secrets
import string
from typing import Any

LOWERCASE_CHARS: str = string.ascii_lowercase
UPPERCASE_CHARS: str = string.ascii_uppercase
DIGIT_CHARS: str = string.digits
SPECIAL_CHARS: str = "!@#$%^&*()-_=+[]{}|;:,.<>?"


def calculate_entropy(password: str) -> float:
    """Calculate Shannon password entropy in bits.

    Requirements:
    - If password is empty, return 0.0
    - Determine which character pools are present (lowercase, uppercase, digits, special).
    - Sum the lengths of the present pools to get `pool_size`.
    - If pool_size is 0, default to 256.
    - Calculate: entropy = len(password) * math.log2(pool_size)
    - Return round(entropy, 2)

    HINT: Use loops or any() to check membership in LOWERCASE_CHARS, UPPERCASE_CHARS, etc.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def generate_secure_password(
    length: int = 16,
    min_uppercase: int = 2,
    min_lowercase: int = 2,
    min_digits: int = 2,
    min_special: int = 2,
) -> str:
    """Generate a cryptographically secure random password adhering to constraints.

    Requirements:
    - If any min_* count < 0, raise ValueError("Minimum character class counts cannot be negative.")
    - If length < (min_uppercase + min_lowercase + min_digits + min_special):
      raise ValueError("Requested length is smaller than sum of minimum requirements.")
    - Use `secrets.choice()` to guarantee minimum characters for each pool.
    - Fill remaining positions up to `length` using combined pool of all characters.
    - Shuffle the list of characters securely (e.g. Fisher-Yates or secrets random swap) and return "".join(chars).

    HINT: Use for loops with range() to append required characters into a list.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def audit_password_strength(password: str) -> dict[str, Any]:
    """Audit password security strength, scoring, and improvement suggestions.

    Requirements:
    - Calculate entropy using calculate_entropy(password).
    - Check presence of lowercase, uppercase, digits, and special characters.
    - Scoring:
      - Length: >= 16 (+40 pts), >= 12 (+25 pts), >= 8 (+10 pts), else add suggestion to increase length.
      - Each character class present adds +15 pts; if absent, add a helpful suggestion string.
      - Total score capped at 100.
    - Tier determination:
      - entropy >= 80 and score >= 85 -> "Military-Grade / Very Strong"
      - entropy >= 60 and score >= 70 -> "Strong"
      - entropy >= 40 and score >= 50 -> "Moderate"
      - else -> "Weak"
    - Return dictionary with keys:
      "length", "entropy_bits", "score", "tier", "has_lowercase",
      "has_uppercase", "has_digits", "has_special", "suggestions"
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")
