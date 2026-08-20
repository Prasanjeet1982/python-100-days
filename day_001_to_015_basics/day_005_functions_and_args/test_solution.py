"""Day 005 Test Suite: Functions, Parameter Contracts & Defaults

Tests reference implementation (main.py) and verifies positional-only syntax,
keyword-only constraints, batch conversions, and default argument safety.
"""

from __future__ import annotations

import inspect
import pytest

from day_001_to_015_basics.day_005_functions_and_args import main as ref_solution

try:
    from day_001_to_015_basics.day_005_functions_and_args import exercises as student_solution
except ImportError:
    student_solution = None  # type: ignore


# ---------------------------------------------------------------------------
# Signature Constraints & Positional/Keyword Tests
# ---------------------------------------------------------------------------


def test_convert_currency_signature_contracts() -> None:
    """Verify convert_currency enforces positional-only and keyword-only contracts."""
    sig = inspect.signature(ref_solution.convert_currency)
    params = list(sig.parameters.values())

    # amount and rate must be POSITIONAL_ONLY
    assert params[0].kind == inspect.Parameter.POSITIONAL_ONLY
    assert params[1].kind == inspect.Parameter.POSITIONAL_ONLY

    # fee_pct and min_fee must be KEYWORD_ONLY
    assert params[2].kind == inspect.Parameter.KEYWORD_ONLY
    assert params[3].kind == inspect.Parameter.KEYWORD_ONLY


def test_convert_currency_calculation() -> None:
    """Test standard conversion with percentage fee and min fee floors."""
    # $1000 @ 0.90 EUR rate = 900 EUR gross. 1% fee = 9.0 EUR. Net = 891.0 EUR.
    net, fee = ref_solution.convert_currency(1000.0, 0.90, fee_pct=0.01)
    assert net == 891.00
    assert fee == 9.00

    # $100 @ 0.90 = 90 EUR. 1% fee = 0.90 EUR < min_fee 5.0 -> Fee = 5.0, Net = 85.0
    net_min, fee_min = ref_solution.convert_currency(100.0, 0.90, fee_pct=0.01, min_fee=5.0)
    assert net_min == 85.00
    assert fee_min == 5.00


def test_convert_currency_invalid_inputs() -> None:
    """Verify negative amounts, negative rates, or negative fees raise ValueError."""
    with pytest.raises(ValueError, match="cannot be negative"):
        ref_solution.convert_currency(-100.0, 0.9)

    with pytest.raises(ValueError, match="strictly positive"):
        ref_solution.convert_currency(100.0, 0.0)

    with pytest.raises(ValueError, match="cannot be negative"):
        ref_solution.convert_currency(100.0, 0.9, fee_pct=-0.05)


# ---------------------------------------------------------------------------
# Batch Conversion Tests
# ---------------------------------------------------------------------------


def test_batch_convert_multiple_currencies() -> None:
    """Test batch conversion using *args target currencies."""
    conversions = ref_solution.batch_convert(100.0, "USD", "EUR", "GBP")
    assert conversions["EUR"] == 92.00
    assert conversions["GBP"] == 79.00


def test_batch_convert_with_kwargs_custom_rates() -> None:
    """Test batch conversion with dynamic extra_rates kwargs."""
    conversions = ref_solution.batch_convert(
        1000.0, "USD", "BTC", "ETH", BTC=0.015, ETH=0.32
    )
    assert conversions["BTC"] == 15.00
    assert conversions["ETH"] == 320.00


# ---------------------------------------------------------------------------
# Mutable Default Bug Prevention Tests
# ---------------------------------------------------------------------------


def test_record_transaction_default_isolation() -> None:
    """Verify repeated calls with default ledger do NOT bleed state across calls."""
    res1 = ref_solution.record_transaction("tx_001", 100.0, "USD")
    res2 = ref_solution.record_transaction("tx_002", 200.0, "EUR")

    assert len(res1) == 1
    assert res1[0]["tx_id"] == "tx_001"

    assert len(res2) == 1
    assert res2[0]["tx_id"] == "tx_002"
    assert res1 is not res2
