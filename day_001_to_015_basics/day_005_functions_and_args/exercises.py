"""Day 005: Functions, Parameter Contracts & Defaults

Student Exercise Skeleton
Complete the TODO sections below. Use pytest to check your solutions:
    pytest day_001_to_015_basics/day_005_functions_and_args/test_solution.py -v
"""

from __future__ import annotations

from typing import Any

DEFAULT_RATES: dict[str, float] = {
    "USD": 1.0,
    "EUR": 0.92,
    "GBP": 0.79,
    "JPY": 154.50,
    "CAD": 1.36,
    "AUD": 1.52,
    "INR": 83.40,
    "CHF": 0.91,
}


def convert_currency(
    amount: float,
    rate: float,
    /,
    *,
    fee_pct: float = 0.0,
    min_fee: float = 0.0,
) -> tuple[float, float]:
    """Convert amount with exchange rate and calculate fees.

    Requirements:
    - `amount` and `rate` MUST be positional-only parameters.
    - `fee_pct` and `min_fee` MUST be keyword-only parameters with defaults of 0.0.
    - If amount < 0: raise ValueError("Amount to convert cannot be negative.")
    - If rate <= 0: raise ValueError("Exchange rate must be strictly positive.")
    - If fee_pct < 0 or min_fee < 0: raise ValueError("Fees cannot be negative values.")
    - gross_target = amount * rate
    - actual_fee = max(gross_target * fee_pct, min_fee)
    - net_target = max(0.0, gross_target - actual_fee)
    - Return (round(net_target, 2), round(actual_fee, 2))
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def batch_convert(
    base_amount: float,
    base_currency: str,
    *target_currencies: str,
    custom_rates: dict[str, float] | None = None,
    **extra_rates: float,
) -> dict[str, float]:
    """Convert a base amount across multiple target currencies in a single batch.

    Requirements:
    - Build combined rates dict from DEFAULT_RATES, custom_rates, and extra_rates kwargs.
    - If base_currency is not in rates: raise ValueError.
    - For each target currency in *target_currencies:
      - If target is not in rates: raise ValueError.
      - Convert base_amount to USD, then from USD to target.
      - Store rounded amount (2 decimals) in results dict.
    - Return dict of {target_currency: converted_amount}.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def record_transaction(
    tx_id: str,
    amount: float,
    currency: str,
    description: str = "Standard Exchange",
    ledger: list[dict[str, Any]] | None = None,
) -> list[dict[str, Any]]:
    """Record a currency transaction into a ledger without mutable default side effects.

    Requirements:
    - Avoid mutable default argument trap by initializing ledger = [] if ledger is None.
    - Append dict {"tx_id": tx_id, "amount": round(amount, 2), "currency": currency.upper(), "description": description}
    - Return ledger.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")
