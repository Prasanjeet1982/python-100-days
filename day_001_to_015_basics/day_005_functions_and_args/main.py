"""Day 005: Functions, Parameter Contracts & Defaults

Reference Implementation: Multi-Unit Financial Conversion & Currency Suite
Demonstrates positional-only (/), keyword-only (*), *args, **kwargs,
safe default parameters, and currency conversion algorithms in Python 3.11+.
"""

from __future__ import annotations

import sys
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

# Base exchange rates relative to 1.0 USD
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
    """Convert an amount using an exchange rate and calculate applicable conversion fees.

    Args:
        amount: Positional-only source amount to convert (must be >= 0).
        rate: Positional-only exchange rate multiplier (must be > 0).
        fee_pct: Keyword-only fee percentage (e.g. 0.015 for 1.5%).
        min_fee: Keyword-only minimum fee in target currency units.

    Returns:
        A tuple of (net_converted_amount, fee_amount) rounded to 2 decimal places.

    Raises:
        ValueError: If amount < 0, rate <= 0, or fee parameters are negative.
    """
    if amount < 0:
        raise ValueError("Amount to convert cannot be negative.")
    if rate <= 0:
        raise ValueError("Exchange rate must be strictly positive.")
    if fee_pct < 0 or min_fee < 0:
        raise ValueError("Fees cannot be negative values.")

    gross_target = amount * rate
    pct_fee_amount = gross_target * fee_pct
    actual_fee = max(pct_fee_amount, min_fee)

    net_target = max(0.0, gross_target - actual_fee)
    return (round(net_target, 2), round(actual_fee, 2))


def batch_convert(
    base_amount: float,
    base_currency: str,
    *target_currencies: str,
    custom_rates: dict[str, float] | None = None,
    **extra_rates: float,
) -> dict[str, float]:
    """Convert a base amount across multiple target currencies in a single batch.

    Args:
        base_amount: Quantity of base currency.
        base_currency: 3-letter currency code of base (e.g., 'USD').
        *target_currencies: Variable number of target currency codes (e.g., 'EUR', 'GBP').
        custom_rates: Optional dictionary of rate overrides.
        **extra_rates: Extra exchange rates passed as kwargs (e.g., BTC=0.000015).

    Returns:
        Dictionary mapping each target currency to the converted amount.

    Raises:
        ValueError: If base_currency or any requested currency is unsupported.
    """
    rates = DEFAULT_RATES.copy()
    if custom_rates:
        rates.update(custom_rates)
    if extra_rates:
        rates.update(extra_rates)

    base_curr = base_currency.strip().upper()
    if base_curr not in rates:
        raise ValueError(f"Base currency '{base_currency}' has no defined exchange rate.")

    # Convert base amount to USD first
    rate_to_usd = 1.0 / rates[base_curr]
    usd_equivalent = base_amount * rate_to_usd

    results: dict[str, float] = {}

    for target in target_currencies:
        tgt_code = target.strip().upper()
        if tgt_code not in rates:
            raise ValueError(f"Unsupported target currency: '{target}'")

        target_rate = rates[tgt_code]
        converted = usd_equivalent * target_rate
        results[tgt_code] = round(converted, 2)

    return results


def record_transaction(
    tx_id: str,
    amount: float,
    currency: str,
    description: str = "Standard Exchange",
    ledger: list[dict[str, Any]] | None = None,
) -> list[dict[str, Any]]:
    """Record a currency transaction into a ledger without mutable default side effects.

    Args:
        tx_id: Unique transaction reference string.
        amount: Numerical amount.
        currency: Currency code.
        description: Note or categorization.
        ledger: Target ledger list (if None, a new list is instantiated).

    Returns:
        The ledger list with the new transaction appended.
    """
    if ledger is None:
        ledger = []

    ledger.append({
        "tx_id": tx_id,
        "amount": round(amount, 2),
        "currency": currency.upper(),
        "description": description,
    })
    return ledger


def interactive_cli() -> None:
    """Run an interactive demonstration of currency conversion operations."""
    print("\n💱 --- 100 Days of Python: Day 005 Currency Suite --- 💱\n")
    print("Converting $1,000 USD to EUR, GBP, JPY, CAD:")
    conversions = batch_convert(1000.0, "USD", "EUR", "GBP", "JPY", "CAD")
    for curr, val in conversions.items():
        print(f"  • {curr}: {val:,.2f}")

    print("\nConverting 500 USD to EUR with 2% fee ($5 min):")
    net, fee = convert_currency(500.0, 0.92, fee_pct=0.02, min_fee=5.0)
    print(f"  • Net EUR Received : {net:,.2f}")
    print(f"  • Fee Deducted     : {fee:,.2f}")


if __name__ == "__main__":
    interactive_cli()
