"""Day 003: Loops, Iterators & List Sequences

Reference Implementation: Cryptographic Password Generator & Password Strength Auditor
Demonstrates loops (for/while), list manipulation, slicing, enumerate, zip,
secrets module CSPRNG, and entropy calculations in Python 3.11+.
"""

from __future__ import annotations

import math
import secrets
import string
import sys
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

# Character Pools
LOWERCASE_CHARS: str = string.ascii_lowercase
UPPERCASE_CHARS: str = string.ascii_uppercase
DIGIT_CHARS: str = string.digits
SPECIAL_CHARS: str = "!@#$%^&*()-_=+[]{}|;:,.<>?"


def calculate_entropy(password: str) -> float:
    """Calculate the Shannon information entropy of a password in bits.

    Formula: Entropy = Length * log2(Pool Size)
    Pool size is computed dynamically based on character classes present.

    Args:
        password: The password string to evaluate.

    Returns:
        Entropy in bits as a float rounded to 2 decimal places.
    """
    if not password:
        return 0.0

    pool_size = 0
    has_lower = False
    has_upper = False
    has_digits = False
    has_special = False

    # Iterate through characters using a loop
    for char in password:
        if char in LOWERCASE_CHARS and not has_lower:
            pool_size += len(LOWERCASE_CHARS)
            has_lower = True
        elif char in UPPERCASE_CHARS and not has_upper:
            pool_size += len(UPPERCASE_CHARS)
            has_upper = True
        elif char in DIGIT_CHARS and not has_digits:
            pool_size += len(DIGIT_CHARS)
            has_digits = True
        elif char in SPECIAL_CHARS and not has_special:
            pool_size += len(SPECIAL_CHARS)
            has_special = True

    if pool_size == 0:
        pool_size = 256  # Fallback for unicode / unlisted characters

    entropy_bits = len(password) * math.log2(pool_size)
    return round(entropy_bits, 2)


def generate_secure_password(
    length: int = 16,
    min_uppercase: int = 2,
    min_lowercase: int = 2,
    min_digits: int = 2,
    min_special: int = 2,
) -> str:
    """Generate a cryptographically secure random password adhering to character constraints.

    Args:
        length: Total character length (must be >= sum of minimum character requirements).
        min_uppercase: Minimum required uppercase letters (A-Z).
        min_lowercase: Minimum required lowercase letters (a-z).
        min_digits: Minimum required numeric digits (0-9).
        min_special: Minimum required special symbols.

    Returns:
        A shuffled, cryptographically secure password string.

    Raises:
        ValueError: If constraints are negative or exceed the total requested length.
    """
    min_total = min_uppercase + min_lowercase + min_digits + min_special

    if length < min_total:
        raise ValueError(
            f"Requested length ({length}) is smaller than sum of minimum requirements ({min_total})."
        )
    if any(m < 0 for m in (min_uppercase, min_lowercase, min_digits, min_special)):
        raise ValueError("Minimum character class counts cannot be negative.")

    password_chars: list[str] = []

    # 1. Guarantee minimum counts for each character class
    for _ in range(min_lowercase):
        password_chars.append(secrets.choice(LOWERCASE_CHARS))

    for _ in range(min_uppercase):
        password_chars.append(secrets.choice(UPPERCASE_CHARS))

    for _ in range(min_digits):
        password_chars.append(secrets.choice(DIGIT_CHARS))

    for _ in range(min_special):
        password_chars.append(secrets.choice(SPECIAL_CHARS))

    # 2. Fill remaining positions with a combined pool
    full_pool = LOWERCASE_CHARS + UPPERCASE_CHARS + DIGIT_CHARS + SPECIAL_CHARS
    remaining_length = length - len(password_chars)

    for _ in range(remaining_length):
        password_chars.append(secrets.choice(full_pool))

    # 3. Cryptographically shuffle list elements (Fisher-Yates via secrets)
    shuffled_chars = password_chars.copy()
    for i in range(len(shuffled_chars) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        shuffled_chars[i], shuffled_chars[j] = shuffled_chars[j], shuffled_chars[i]

    return "".join(shuffled_chars)


def audit_password_strength(password: str) -> dict[str, Any]:
    """Audit a password for complexity, entropy, and compliance with security baselines.

    Args:
        password: Password string to inspect.

    Returns:
        Dictionary containing entropy, score (0-100), tier, and recommendations.
    """
    length = len(password)
    entropy = calculate_entropy(password)

    # Check presence of character classes using loops
    has_lower = any(c in LOWERCASE_CHARS for c in password)
    has_upper = any(c in UPPERCASE_CHARS for c in password)
    has_digit = any(c in DIGIT_CHARS for c in password)
    has_special = any(c in SPECIAL_CHARS for c in password)

    suggestions: list[str] = []
    score = 0

    # Length scoring
    if length >= 16:
        score += 40
    elif length >= 12:
        score += 25
    elif length >= 8:
        score += 10
    else:
        suggestions.append("Increase password length to at least 12–16 characters.")

    # Character class diversity scoring (15 points each)
    if has_lower:
        score += 15
    else:
        suggestions.append("Add lowercase letters.")

    if has_upper:
        score += 15
    else:
        suggestions.append("Add uppercase letters.")

    if has_digit:
        score += 15
    else:
        suggestions.append("Add numeric digits.")

    if has_special:
        score += 15
    else:
        suggestions.append("Add special characters (e.g. !@#$%).")

    # Determine qualitative tier based on entropy & score
    if entropy >= 80 and score >= 85:
        tier = "Military-Grade / Very Strong"
    elif entropy >= 60 and score >= 70:
        tier = "Strong"
    elif entropy >= 40 and score >= 50:
        tier = "Moderate"
    else:
        tier = "Weak"

    return {
        "password_masked": (password[:2] + "*" * max(0, length - 4) + password[-2:]) if length > 4 else "****",
        "length": length,
        "entropy_bits": entropy,
        "score": min(score, 100),
        "tier": tier,
        "has_lowercase": has_lower,
        "has_uppercase": has_upper,
        "has_digits": has_digit,
        "has_special": has_special,
        "suggestions": suggestions,
    }


def interactive_cli() -> None:
    """Prompt user to generate or audit passwords."""
    print("\n🔐 --- 100 Days of Python: Day 003 Cryptographic Password Vault --- 🔐\n")
    print("1. Generate New Cryptographic Password")
    print("2. Audit Existing Password Strength")

    choice = input("\nSelect option (1 or 2, default: 1): ").strip() or "1"

    if choice == "1":
        len_raw = input("Enter desired password length (default: 16): ").strip()
        length = int(len_raw) if len_raw else 16

        pwd = generate_secure_password(length=length)
        audit = audit_password_strength(pwd)

        print("\n" + "=" * 50)
        print(f"Generated Password : {pwd}")
        print(f"Entropy Rating     : {audit['entropy_bits']} bits")
        print(f"Strength Tier      : {audit['tier']}")
        print(f"Security Score     : {audit['score']} / 100")
        print("=" * 50 + "\n")

    elif choice == "2":
        test_pwd = input("Enter password to audit: ").strip()
        if not test_pwd:
            print("Password cannot be empty.", file=sys.stderr)
            return

        audit = audit_password_strength(test_pwd)
        print("\n" + "=" * 50)
        print(f"Audited Target     : {audit['password_masked']}")
        print(f"Length             : {audit['length']} chars")
        print(f"Entropy            : {audit['entropy_bits']} bits")
        print(f"Strength Tier      : {audit['tier']}")
        print(f"Score              : {audit['score']} / 100")
        if audit["suggestions"]:
            print("\nRecommended Fixes:")
            for idx, item in enumerate(audit["suggestions"], start=1):
                print(f"  {idx}. {item}")
        else:
            print("\n✨ Meets enterprise security standards!")
        print("=" * 50 + "\n")


if __name__ == "__main__":
    interactive_cli()
