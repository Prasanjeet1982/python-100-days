"""Day 001: Variables, Built-in Types & Interactive CLI

Student Exercise Skeleton
Complete the TODO sections below. Use pytest to check your solutions:
    pytest day_001_to_015_basics/day_001_variables_and_types/test_solution.py -v
"""

from __future__ import annotations

from typing import Any


def classify_experience_tier(years: int | float) -> str:
    """Classify seniority tier based on years of experience.

    Requirements:
    - If years < 0: raise ValueError("Years of experience cannot be negative.")
    - If years < 2: return "Junior"
    - If 2 <= years < 5: return "Mid-Level"
    - If 5 <= years < 8: return "Senior"
    - If years >= 8: return "Staff/Principal"

    HINT: Use if / elif / else statements and check for negative values first.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def calculate_annual_rate(
    hourly_rate: float,
    hours_per_week: float = 40.0,
    weeks_per_year: float = 52.0,
) -> float:
    """Calculate annual gross compensation from an hourly billing rate.

    Requirements:
    - If hourly_rate < 0, hours_per_week < 0, or weeks_per_year < 0:
      raise ValueError("Rates and time units must be non-negative values.")
    - Return the product: hourly_rate * hours_per_week * weeks_per_year as a float.

    HINT: Check for negative values first, then compute the multiplication.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def format_currency(amount: float, symbol: str = "$") -> str:
    """Format a float into a localized currency string.

    Requirements:
    - Format amount with the provided symbol, thousands separators, and 2 decimal places.
    - Example: format_currency(123456.789) -> "$123,456.79"
    - Example: format_currency(50, symbol="€") -> "€50.00"

    HINT: Use Python f-string formatting specifiers: f"{symbol}{amount:,.2f}"
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def build_developer_profile(
    name: str,
    years_experience: float,
    primary_language: str,
    hourly_rate: float,
    is_remote: bool,
    focus_area: str = "Full-Stack Engineering",
) -> dict[str, Any]:
    """Construct an enriched developer profile dictionary.

    Requirements:
    - Strip whitespace from name. If name is empty, raise ValueError("Developer name cannot be empty.")
    - Use classify_experience_tier() to compute 'tier'.
    - Use calculate_annual_rate() to compute 'annual_gross'.
    - Compute 'daily_rate' as hourly_rate * 8.0.
    - Return a dictionary with keys:
      {
          "name": str,
          "years_experience": float,
          "tier": str,
          "primary_language": str (in Title Case),
          "focus_area": str,
          "hourly_rate": float,
          "daily_rate": float,
          "annual_gross": float,
          "is_remote": bool
      }
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")
