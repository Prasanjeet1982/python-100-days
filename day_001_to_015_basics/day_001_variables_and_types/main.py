"""Day 001: Variables, Built-in Types & Interactive CLI

Reference Implementation: Developer Persona & Tech Stack Profile Generator
A production-ready CLI application demonstrating type annotations, type casting,
f-string formatting, and user input processing in Python 3.11+.
"""

from __future__ import annotations

import sys
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def classify_experience_tier(years: int | float) -> str:
    """Classify a developer's seniority tier based on years of experience.

    Args:
        years: Total years of professional software engineering experience.

    Returns:
        A string representing the seniority tier:
        - "Junior" for < 2 years
        - "Mid-Level" for 2 to < 5 years
        - "Senior" for 5 to < 8 years
        - "Staff/Principal" for >= 8 years

    Raises:
        ValueError: If years is negative.
    """
    if years < 0:
        raise ValueError("Years of experience cannot be negative.")

    if years < 2:
        return "Junior"
    elif years < 5:
        return "Mid-Level"
    elif years < 8:
        return "Senior"
    else:
        return "Staff/Principal"


def calculate_annual_rate(
    hourly_rate: float,
    hours_per_week: float = 40.0,
    weeks_per_year: float = 52.0,
) -> float:
    """Calculate projected annual gross compensation from an hourly billing rate.

    Args:
        hourly_rate: Hourly rate in USD (or base currency).
        hours_per_week: Standard weekly working hours (default: 40.0).
        weeks_per_year: Total billing weeks per year (default: 52.0).

    Returns:
        Total computed annual earnings as a float.

    Raises:
        ValueError: If any calculation parameter is negative.
    """
    if hourly_rate < 0 or hours_per_week < 0 or weeks_per_year < 0:
        raise ValueError("Rates and time units must be non-negative values.")

    return float(hourly_rate * hours_per_week * weeks_per_year)


def format_currency(amount: float, symbol: str = "$") -> str:
    """Format a numerical amount into a localized currency string.

    Args:
        amount: Numerical amount to format.
        symbol: Currency symbol prefix (default: "$").

    Returns:
        Formatted string with commas and two decimal places (e.g., "$120,500.00").
    """
    return f"{symbol}{amount:,.2f}"


def build_developer_profile(
    name: str,
    years_experience: float,
    primary_language: str,
    hourly_rate: float,
    is_remote: bool,
    focus_area: str = "Full-Stack Engineering",
) -> dict[str, Any]:
    """Construct a validated, enriched developer profile dictionary.

    Args:
        name: Full name or handle of the developer.
        years_experience: Years of experience.
        primary_language: Main programming language (e.g., 'Python', 'Rust').
        hourly_rate: Hourly consulting/salary rate.
        is_remote: Remote availability flag.
        focus_area: Primary specialization domain.

    Returns:
        Dictionary with raw and computed profile metrics.
    """
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Developer name cannot be empty.")

    tier = classify_experience_tier(years_experience)
    annual_gross = calculate_annual_rate(hourly_rate)
    daily_rate = hourly_rate * 8.0

    lang = primary_language.strip()
    if not lang.isupper():
        lang = lang.title()

    return {
        "name": clean_name,
        "years_experience": float(years_experience),
        "tier": tier,
        "primary_language": lang,
        "focus_area": focus_area.strip(),
        "hourly_rate": float(hourly_rate),
        "daily_rate": daily_rate,
        "annual_gross": annual_gross,
        "is_remote": bool(is_remote),
    }


def generate_developer_card(profile: dict[str, Any]) -> str:
    """Render a stylized ASCII card from a developer profile dictionary.

    Args:
        profile: Enriched profile dictionary from build_developer_profile().

    Returns:
        A multi-line ASCII representation of the developer persona.
    """
    remote_badge = "[REMOTE READY]" if profile.get("is_remote", False) else "[ONSITE/HYBRID]"
    annual_str = format_currency(profile.get("annual_gross", 0.0))
    hourly_str = format_currency(profile.get("hourly_rate", 0.0))
    daily_str = format_currency(profile.get("daily_rate", 0.0))
    stack_info = f"{profile.get('primary_language', 'N/A')} ({profile.get('focus_area', 'General')})"

    card_lines = [
        "╔══════════════════════════════════════════════════════════════╗",
        "║                   DEVELOPER PROFILE CARD                     ║",
        "╠══════════════════════════════════════════════════════════════╣",
        f"║ Name        : {profile.get('name', 'N/A'):<45} ║",
        f"║ Seniority   : {profile.get('tier', 'N/A'):<45} ║",
        f"║ Experience  : {profile.get('years_experience', 0.0):.1f} Years{'':<36} ║",
        f"║ Stack       : {stack_info:<45} ║",
        f"║ Status      : {remote_badge:<45} ║",
        "╟──────────────────────────────────────────────────────────────╢",
        f"║ Hourly Rate : {hourly_str:<45} ║",
        f"║ Daily Rate  : {daily_str:<45} ║",
        f"║ Projected/Yr: {annual_str:<45} ║",
        "╚══════════════════════════════════════════════════════════════╝",
    ]
    return "\n".join(card_lines)


def interactive_cli() -> None:
    """Prompt the user for developer details and display the profile card."""
    print("\n🚀 --- 100 Days of Python: Day 001 Developer Persona Generator --- 🚀\n")

    try:
        name = input("Enter developer full name: ").strip()
        if not name:
            name = "Ada Lovelace"
            print(f"  -> Defaulting name to: {name}")

        years_raw = input("Enter years of experience (e.g. 4.5): ").strip()
        years = float(years_raw) if years_raw else 3.0

        lang = input("Enter primary language (default: Python): ").strip()
        if not lang:
            lang = "Python"

        focus = input("Enter focus area (default: Backend Systems): ").strip()
        if not focus:
            focus = "Backend Systems"

        rate_raw = input("Enter hourly rate in USD (default: 85.0): ").strip()
        rate = float(rate_raw) if rate_raw else 85.0

        remote_raw = input("Open to remote work? (y/n, default: y): ").strip().lower()
        is_remote = remote_raw in ("y", "yes", "true", "1", "")

        profile = build_developer_profile(
            name=name,
            years_experience=years,
            primary_language=lang,
            hourly_rate=rate,
            is_remote=is_remote,
            focus_area=focus,
        )

        print("\n" + generate_developer_card(profile) + "\n")
        print("✨ Profile generated successfully!\n")

    except ValueError as err:
        print(f"\n❌ Error parsing input: {err}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    interactive_cli()
