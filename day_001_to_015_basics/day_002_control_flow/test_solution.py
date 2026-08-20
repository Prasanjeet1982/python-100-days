"""Day 002 Test Suite: Control Flow & Conditional Logic

Tests reference implementation (main.py) and validates loyalty discounts,
tip calculations, pattern matching, and bill splitting logic.
"""

from __future__ import annotations

import pytest

from day_001_to_015_basics.day_002_control_flow import main as ref_solution

try:
    from day_001_to_015_basics.day_002_control_flow import exercises as student_solution
except ImportError:
    student_solution = None  # type: ignore

# ---------------------------------------------------------------------------
# Loyalty Discount Tests
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("tier_input", "expected_rate"),
    [
        ("Platinum", 0.20),
        ("platinum", 0.20),
        ("PLATINUM", 0.20),
        ("Gold", 0.15),
        ("gold", 0.15),
        ("Silver", 0.10),
        ("silver", 0.10),
        ("Bronze", 0.05),
        ("bronze", 0.05),
        ("None", 0.00),
        ("Standard", 0.00),
        ("Guest", 0.00),
        ("unknown_tier", 0.00),
        ("", 0.00),
    ],
)
def test_get_loyalty_discount_rate(tier_input: str, expected_rate: float) -> None:
    """Test loyalty discount rate across various tiers and casing."""
    assert ref_solution.get_loyalty_discount_rate(tier_input) == expected_rate


# ---------------------------------------------------------------------------
# Tip Rate Calculation Tests
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("rating_input", "expected_rate"),
    [
        ("excellent", 0.25),
        ("EXCELLENT", 0.25),
        ("5", 0.25),
        ("good", 0.20),
        ("4", 0.20),
        ("fair", 0.15),
        ("average", 0.15),
        ("3", 0.15),
        ("poor", 0.10),
        ("bad", 0.10),
        ("1", 0.10),
        ("2", 0.10),
    ],
)
def test_get_recommended_tip_rate_valid(rating_input: str, expected_rate: float) -> None:
    """Test tip recommendation for standard ratings."""
    assert ref_solution.get_recommended_tip_rate(rating_input) == expected_rate


def test_get_recommended_tip_rate_invalid() -> None:
    """Verify that an unsupported service rating raises ValueError."""
    with pytest.raises(ValueError, match="Unknown service rating"):
        ref_solution.get_recommended_tip_rate("terrible_and_unsupported")


# ---------------------------------------------------------------------------
# Bill Breakdown Calculation Tests
# ---------------------------------------------------------------------------


def test_calculate_bill_breakdown_standard() -> None:
    """Test full calculation for a typical dining scenario."""
    result = ref_solution.calculate_bill_breakdown(
        subtotal=100.0,
        num_people=2,
        loyalty_tier="Gold",  # 15% discount -> $85.00 discounted subtotal
        service_rating="Good",  # 20% tip on $85.00 -> $17.00
        tax_rate=0.10,  # 10% tax on $85.00 -> $8.50
    )

    assert result["subtotal"] == 100.0
    assert result["discount_rate"] == 0.15
    assert result["discount_amount"] == 15.0
    assert result["discounted_subtotal"] == 85.0
    assert result["tax_amount"] == 8.50
    assert result["tip_amount"] == 17.00
    # Grand total: 85.0 + 8.50 + 17.00 = 110.50
    assert result["grand_total"] == 110.50
    # Share per person: 110.50 / 2 = 55.25
    assert result["per_person_share"] == 55.25


def test_calculate_bill_breakdown_custom_tip() -> None:
    """Test overriding service rating tip with explicit custom tip rate."""
    result = ref_solution.calculate_bill_breakdown(
        subtotal=200.0,
        num_people=4,
        loyalty_tier="None",
        custom_tip_rate=0.18,
        tax_rate=0.08,
    )
    assert result["discount_amount"] == 0.0
    assert result["discounted_subtotal"] == 200.0
    assert result["tip_rate"] == 0.18
    assert result["tip_amount"] == 36.00
    assert result["tax_amount"] == 16.00
    assert result["grand_total"] == 252.00
    assert result["per_person_share"] == 63.00


# ---------------------------------------------------------------------------
# Validation and Error Handling Tests
# ---------------------------------------------------------------------------


def test_negative_subtotal_raises() -> None:
    """Verify negative subtotal raises ValueError."""
    with pytest.raises(ValueError, match="Subtotal cannot be negative"):
        ref_solution.calculate_bill_breakdown(subtotal=-10.0, num_people=2)


def test_zero_or_negative_people_raises() -> None:
    """Verify zero or negative diners count raises ValueError."""
    with pytest.raises(ValueError, match="must be at least 1"):
        ref_solution.calculate_bill_breakdown(subtotal=100.0, num_people=0)


def test_negative_tax_or_tip_raises() -> None:
    """Verify negative tax rate or tip rate raises ValueError."""
    with pytest.raises(ValueError, match="Tax rate cannot be negative"):
        ref_solution.calculate_bill_breakdown(subtotal=100.0, num_people=1, tax_rate=-0.05)

    with pytest.raises(ValueError, match="Tip rate cannot be negative"):
        ref_solution.calculate_bill_breakdown(
            subtotal=100.0, num_people=1, custom_tip_rate=-0.10
        )


def test_render_receipt_output() -> None:
    """Verify generated receipt string includes required details."""
    breakdown = ref_solution.calculate_bill_breakdown(
        subtotal=100.0,
        num_people=2,
        loyalty_tier="Silver",
        service_rating="Excellent",
    )
    receipt = ref_solution.render_receipt(breakdown, restaurant_name="Cyber Cafe")

    assert "Cyber Cafe" in receipt
    assert "Raw Subtotal" in receipt
    assert "GRAND TOTAL" in receipt
    assert "SHARE PER PERSON" in receipt
