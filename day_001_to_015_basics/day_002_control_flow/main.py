"""Day 002: Control Flow & Conditional Logic

Reference Implementation: Smart Bill Splitter & Tiered Loyalty Pricing Engine
Demonstrates if/elif/else branching, match-case pattern matching, boolean logic,
defensive validation, and formatted terminal receipts in Python 3.11+.
"""

from __future__ import annotations

import sys
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def get_loyalty_discount_rate(tier: str) -> float:
    """Retrieve the discount multiplier based on customer loyalty membership tier.

    Uses modern Python 3.10+ match-case pattern matching.

    Args:
        tier: Loyalty status ('platinum', 'gold', 'silver', 'bronze', or 'none').

    Returns:
        Discount percentage as a float between 0.00 and 0.20.
    """
    normalized_tier = tier.strip().lower()

    match normalized_tier:
        case "platinum":
            return 0.20
        case "gold":
            return 0.15
        case "silver":
            return 0.10
        case "bronze":
            return 0.05
        case "none" | "standard" | "guest" | _:
            return 0.00


def get_recommended_tip_rate(service_rating: str) -> float:
    """Calculate recommended tip rate based on dining experience quality.

    Args:
        service_rating: Experience evaluation ('excellent', 'good', 'fair', 'poor').

    Returns:
        Tip percentage as a float between 0.10 and 0.25.

    Raises:
        ValueError: If service rating is not recognized.
    """
    rating = service_rating.strip().lower()

    match rating:
        case "excellent" | "5":
            return 0.25
        case "good" | "4":
            return 0.20
        case "fair" | "average" | "3":
            return 0.15
        case "poor" | "bad" | "1" | "2":
            return 0.10
        case _:
            raise ValueError(
                f"Unknown service rating: '{service_rating}'. Expected: excellent, good, fair, or poor."
            )


def calculate_bill_breakdown(
    subtotal: float,
    num_people: int,
    loyalty_tier: str = "none",
    service_rating: str = "good",
    custom_tip_rate: float | None = None,
    tax_rate: float = 0.085,
) -> dict[str, float]:
    """Compute detailed financial breakdown for split dining bill.

    Args:
        subtotal: Raw subtotal in USD.
        num_people: Number of people splitting the bill (must be >= 1).
        loyalty_tier: Membership tier for discounts.
        service_rating: Service quality for automatic tip calculation.
        custom_tip_rate: Explicit tip rate overriding service_rating if provided.
        tax_rate: Regional sales tax rate (default: 8.5% or 0.085).

    Returns:
        Dictionary containing all line items and per-person share.

    Raises:
        ValueError: If subtotal, num_people, tax_rate, or tip rate are out of bounds.
    """
    if subtotal < 0:
        raise ValueError("Subtotal cannot be negative.")
    if num_people < 1:
        raise ValueError("Number of people splitting the bill must be at least 1.")
    if tax_rate < 0:
        raise ValueError("Tax rate cannot be negative.")

    # 1. Determine discount rate
    discount_rate = get_loyalty_discount_rate(loyalty_tier)
    discount_amount = round(subtotal * discount_rate, 2)
    discounted_subtotal = round(subtotal - discount_amount, 2)

    # 2. Determine tip rate
    if custom_tip_rate is not None:
        if custom_tip_rate < 0:
            raise ValueError("Tip rate cannot be negative.")
        tip_rate = custom_tip_rate
    else:
        tip_rate = get_recommended_tip_rate(service_rating)

    # 3. Calculate tax and tip (applied to discounted subtotal)
    tax_amount = round(discounted_subtotal * tax_rate, 2)
    tip_amount = round(discounted_subtotal * tip_rate, 2)

    # 4. Total and split
    grand_total = round(discounted_subtotal + tax_amount + tip_amount, 2)
    per_person_share = round(grand_total / num_people, 2)

    return {
        "subtotal": round(subtotal, 2),
        "discount_rate": discount_rate,
        "discount_amount": discount_amount,
        "discounted_subtotal": discounted_subtotal,
        "tax_rate": tax_rate,
        "tax_amount": tax_amount,
        "tip_rate": tip_rate,
        "tip_amount": tip_amount,
        "grand_total": grand_total,
        "num_people": float(num_people),
        "per_person_share": per_person_share,
    }


def render_receipt(breakdown: dict[str, Any], restaurant_name: str = "The Python Bistro") -> str:
    """Format the calculated bill breakdown into a clean receipt slip.

    Args:
        breakdown: Output dictionary from calculate_bill_breakdown().
        restaurant_name: Header branding for receipt.

    Returns:
        Formatted multi-line text receipt.
    """
    lines = [
        "==========================================",
        f"{restaurant_name:^42}",
        "         ITEMIZED DINING RECEIPT          ",
        "==========================================",
        f"Raw Subtotal            : ${breakdown['subtotal']:>10.2f}",
    ]

    if breakdown["discount_amount"] > 0:
        discount_pct = int(breakdown["discount_rate"] * 100)
        lines.append(f"Loyalty Discount ({discount_pct:>2}%)  : -${breakdown['discount_amount']:>9.2f}")
        lines.append(f"Discounted Subtotal     : ${breakdown['discounted_subtotal']:>10.2f}")

    tax_pct = breakdown["tax_rate"] * 100
    tip_pct = breakdown["tip_rate"] * 100

    lines.extend(
        [
            f"Sales Tax ({tax_pct:>4.1f}%)        : ${breakdown['tax_amount']:>10.2f}",
            f"Gratuity / Tip ({tip_pct:>2.0f}%)    : ${breakdown['tip_amount']:>10.2f}",
            "------------------------------------------",
            f"GRAND TOTAL             : ${breakdown['grand_total']:>10.2f}",
            "==========================================",
            f"Diners Splitting Bill   : {int(breakdown['num_people']):>10d}",
            f"SHARE PER PERSON        : ${breakdown['per_person_share']:>10.2f}",
            "==========================================",
            "        Thank you for dining with us!     ",
        ]
    )
    return "\n".join(lines)


def interactive_cli() -> None:
    """Prompt user for dining details and display receipt breakdown."""
    print("\n🧾 --- 100 Days of Python: Day 002 Smart Bill Splitter --- 🧾\n")

    try:
        subtotal_raw = input("Enter bill subtotal ($): ").strip()
        subtotal = float(subtotal_raw) if subtotal_raw else 150.00

        people_raw = input("Enter number of guests splitting (default: 3): ").strip()
        num_people = int(people_raw) if people_raw else 3

        tier = input("Enter loyalty tier (Platinum/Gold/Silver/Bronze/None, default: Gold): ").strip()
        if not tier:
            tier = "Gold"

        rating = input("Enter service rating (Excellent/Good/Fair/Poor, default: Good): ").strip()
        if not rating:
            rating = "Good"

        breakdown = calculate_bill_breakdown(
            subtotal=subtotal,
            num_people=num_people,
            loyalty_tier=tier,
            service_rating=rating,
        )

        print("\n" + render_receipt(breakdown) + "\n")

    except ValueError as err:
        print(f"\n❌ Invalid input error: {err}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    interactive_cli()
