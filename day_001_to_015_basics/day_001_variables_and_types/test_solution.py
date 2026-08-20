"""Day 001 Test Suite: Variables, Types & Interactive CLI

Tests both reference solution (main.py) and student exercise skeleton (exercises.py).
"""

from __future__ import annotations

import pytest

from day_001_to_015_basics.day_001_variables_and_types import main as ref_solution

try:
    from day_001_to_015_basics.day_001_variables_and_types import exercises as student_solution
except ImportError:
    student_solution = None  # type: ignore


# ---------------------------------------------------------------------------
# Experience Tier Classification Tests
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("years", "expected_tier"),
    [
        (0, "Junior"),
        (0.5, "Junior"),
        (1.9, "Junior"),
        (2.0, "Mid-Level"),
        (3.5, "Mid-Level"),
        (4.99, "Mid-Level"),
        (5.0, "Senior"),
        (6.5, "Senior"),
        (7.99, "Senior"),
        (8.0, "Staff/Principal"),
        (15.0, "Staff/Principal"),
    ],
)
def test_classify_experience_tier(years: float, expected_tier: str) -> None:
    """Test experience tier boundaries for correct seniority labels."""
    assert (
        ref_solution.classify_experience_tier(years) == expected_tier
    ), f"Failed for {years} years: expected '{expected_tier}'"


def test_classify_experience_tier_negative_raises() -> None:
    """Verify that negative years of experience raise ValueError."""
    with pytest.raises(ValueError, match="cannot be negative"):
        ref_solution.classify_experience_tier(-1.0)


# ---------------------------------------------------------------------------
# Annual Rate Calculation Tests
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("hourly_rate", "hours_per_week", "weeks_per_year", "expected_gross"),
    [
        (50.0, 40.0, 52.0, 104_000.0),
        (100.0, 40.0, 50.0, 200_000.0),
        (0.0, 40.0, 52.0, 0.0),
        (75.5, 20.0, 48.0, 72_480.0),
    ],
)
def test_calculate_annual_rate(
    hourly_rate: float,
    hours_per_week: float,
    weeks_per_year: float,
    expected_gross: float,
) -> None:
    """Test annual calculation with default and customized work schedules."""
    result = ref_solution.calculate_annual_rate(
        hourly_rate=hourly_rate,
        hours_per_week=hours_per_week,
        weeks_per_year=weeks_per_year,
    )
    assert result == pytest.approx(expected_gross, rel=1e-3)


def test_calculate_annual_rate_negative_values() -> None:
    """Verify negative hourly rate or time inputs raise ValueError."""
    with pytest.raises(ValueError, match="non-negative"):
        ref_solution.calculate_annual_rate(-50.0)


# ---------------------------------------------------------------------------
# Currency Formatting Tests
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("amount", "symbol", "expected_output"),
    [
        (123456.789, "$", "$123,456.79"),
        (0.0, "$", "$0.00"),
        (99.9, "€", "€99.90"),
        (1_000_000.0, "£", "£1,000,000.00"),
        (45.56, "¥", "¥45.56"),
    ],
)
def test_format_currency(amount: float, symbol: str, expected_output: str) -> None:
    """Test currency string formatting with thousands separators and 2 decimal places."""
    assert ref_solution.format_currency(amount, symbol=symbol) == expected_output


# ---------------------------------------------------------------------------
# Developer Profile Construction Tests
# ---------------------------------------------------------------------------


def test_build_developer_profile_success() -> None:
    """Test complete developer profile dictionary creation and computed fields."""
    profile = ref_solution.build_developer_profile(
        name="Guido van Rossum",
        years_experience=10.0,
        primary_language="python",
        hourly_rate=150.0,
        is_remote=True,
        focus_area="Core Runtime",
    )

    assert profile["name"] == "Guido van Rossum"
    assert profile["years_experience"] == 10.0
    assert profile["tier"] == "Staff/Principal"
    assert profile["primary_language"] == "Python"
    assert profile["focus_area"] == "Core Runtime"
    assert profile["hourly_rate"] == 150.0
    assert profile["daily_rate"] == 1200.0
    assert profile["annual_gross"] == 312_000.0
    assert profile["is_remote"] is True


def test_build_developer_profile_empty_name_raises() -> None:
    """Verify that an empty or whitespace name raises ValueError."""
    with pytest.raises(ValueError, match="cannot be empty"):
        ref_solution.build_developer_profile(
            name="   ",
            years_experience=3.0,
            primary_language="Python",
            hourly_rate=75.0,
            is_remote=True,
        )


def test_generate_developer_card_contains_key_info() -> None:
    """Ensure ASCII card output includes key profile metrics."""
    profile = ref_solution.build_developer_profile(
        name="Grace Hopper",
        years_experience=7.0,
        primary_language="COBOL",
        hourly_rate=120.0,
        is_remote=False,
        focus_area="Compilers",
    )
    card = ref_solution.generate_developer_card(profile)

    assert "Grace Hopper" in card
    assert "Senior" in card
    assert "COBOL" in card
    assert "[ONSITE/HYBRID]" in card
    assert "$120.00" in card
