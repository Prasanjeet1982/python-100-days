"""Day 002: Control Flow & Conditional Logic

Student Exercise Skeleton
Complete the TODO sections below. Use pytest to check your solutions:
    pytest day_001_to_015_basics/day_002_control_flow/test_solution.py -v
"""

from __future__ import annotations


def get_loyalty_discount_rate(tier: str) -> float:
    """Retrieve discount percentage based on membership tier.

    Requirements:
    - Case-insensitive comparison (e.g. "GOLD", "Gold", "gold" should all match).
    - Match rules:
      - "platinum" -> 0.20
      - "gold"     -> 0.15
      - "silver"   -> 0.10
      - "bronze"   -> 0.05
      - Any other string (or "none") -> 0.00

    HINT: Use Python 3.10+ match tier.strip().lower():
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def get_recommended_tip_rate(service_rating: str) -> float:
    """Calculate recommended tip rate based on service evaluation.

    Requirements:
    - Case-insensitive comparison.
    - Match rules:
      - "excellent" or "5" -> 0.25
      - "good" or "4"      -> 0.20
      - "fair" or "3"      -> 0.15
      - "poor" or "1", "2" -> 0.10
    - If any other unrecognized rating is passed, raise ValueError(f"Unknown service rating: '{service_rating}'.")

    HINT: Use match-case or if/elif/else and raise ValueError for invalid cases.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def calculate_bill_breakdown(
    subtotal: float,
    num_people: int,
    loyalty_tier: str = "none",
    service_rating: str = "good",
    custom_tip_rate: float | None = None,
    tax_rate: float = 0.085,
) -> dict[str, float]:
    """Compute detailed financial breakdown for split dining bill.

    Requirements:
    1. Validation:
       - If subtotal < 0: raise ValueError("Subtotal cannot be negative.")
       - If num_people < 1: raise ValueError("Number of people splitting the bill must be at least 1.")
       - If tax_rate < 0: raise ValueError("Tax rate cannot be negative.")
       - If custom_tip_rate is not None and custom_tip_rate < 0: raise ValueError("Tip rate cannot be negative.")
    2. Calculation:
       - discount_rate = get_loyalty_discount_rate(loyalty_tier)
       - discount_amount = round(subtotal * discount_rate, 2)
       - discounted_subtotal = round(subtotal - discount_amount, 2)
       - tip_rate = custom_tip_rate if custom_tip_rate is not None else get_recommended_tip_rate(service_rating)
       - tax_amount = round(discounted_subtotal * tax_rate, 2)
       - tip_amount = round(discounted_subtotal * tip_rate, 2)
       - grand_total = round(discounted_subtotal + tax_amount + tip_amount, 2)
       - per_person_share = round(grand_total / num_people, 2)
    3. Return dictionary with all keys:
       {
           "subtotal": float,
           "discount_rate": float,
           "discount_amount": float,
           "discounted_subtotal": float,
           "tax_rate": float,
           "tax_amount": float,
           "tip_rate": float,
           "tip_amount": float,
           "grand_total": float,
           "num_people": float,
           "per_person_share": float,
       }
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")
