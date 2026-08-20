"""Day 015 Test Suite: Phase 1 Capstone Finance Tracker

Tests reference implementation (main.py) and verifies transaction validation,
positional/keyword contracts, analytics calculations, and parser configuration.
"""

from __future__ import annotations

import inspect
import pytest

from day_001_to_015_basics.day_015_phase1_capstone_finance_tracker import main as ref_solution

try:
    from day_001_to_015_basics.day_015_phase1_capstone_finance_tracker import exercises as student_solution
except ImportError:
    student_solution = None  # type: ignore


# ---------------------------------------------------------------------------
# Transaction Ingestion & Validation Tests
# ---------------------------------------------------------------------------


def test_create_transaction_signature() -> None:
    """Verify create_transaction enforces positional-only and keyword-only contracts."""
    sig = inspect.signature(ref_solution.create_transaction)
    params = list(sig.parameters.values())

    # tx_type, amount, category, description -> POSITIONAL_ONLY
    assert params[0].kind == inspect.Parameter.POSITIONAL_ONLY
    assert params[1].kind == inspect.Parameter.POSITIONAL_ONLY
    assert params[2].kind == inspect.Parameter.POSITIONAL_ONLY
    assert params[3].kind == inspect.Parameter.POSITIONAL_ONLY

    # tags, date_iso, tx_id -> KEYWORD_ONLY
    assert params[4].kind == inspect.Parameter.KEYWORD_ONLY
    assert params[5].kind == inspect.Parameter.KEYWORD_ONLY
    assert params[6].kind == inspect.Parameter.KEYWORD_ONLY


def test_create_transaction_success() -> None:
    """Test creating valid income and expense transactions."""
    tx = ref_solution.create_transaction(
        "expense", 45.50, "Dining", "Lunch with team", tags={"Food", "work"}, tx_id=1
    )
    assert tx["id"] == 1
    assert tx["type"] == "expense"
    assert tx["amount"] == 45.50
    assert tx["category"] == "Dining"
    assert tx["tags"] == ["food", "work"]


def test_create_transaction_invalid_inputs_raise() -> None:
    """Verify invalid types or zero/negative amounts raise InvalidTransactionError."""
    with pytest.raises(ref_solution.InvalidTransactionError, match="Invalid transaction type"):
        ref_solution.create_transaction("transfer", 100.0, "Bank", "Transfer")

    with pytest.raises(ref_solution.InvalidTransactionError, match="strictly positive"):
        ref_solution.create_transaction("expense", -20.0, "Food", "Groceries")


# ---------------------------------------------------------------------------
# Financial Analytics Tests
# ---------------------------------------------------------------------------


def test_compute_financial_analytics() -> None:
    """Test summary analytics, net savings, and category spending breakdown."""
    transactions = [
        {"id": 1, "type": "income", "amount": 5000.0, "category": "Salary"},
        {"id": 2, "type": "expense", "amount": 1200.0, "category": "Housing"},
        {"id": 3, "type": "expense", "amount": 300.0, "category": "Food"},
        {"id": 4, "type": "expense", "amount": 100.0, "category": "Food"},
    ]
    budgets = {"Housing": 1500.0, "Food": 350.0}

    analytics = ref_solution.compute_financial_analytics(transactions, budgets=budgets)

    assert analytics["total_income"] == 5000.0
    assert analytics["total_expenses"] == 1600.0
    assert analytics["net_savings"] == 3400.0
    assert analytics["savings_rate_pct"] == 68.0  # 3400 / 5000 * 100 = 68%

    # Category breakdowns
    assert analytics["category_spending"]["Housing"] == 1200.0
    assert analytics["category_spending"]["Food"] == 400.0

    # Budget overages
    assert analytics["budget_status"]["Housing"]["is_over_budget"] is False
    assert analytics["budget_status"]["Food"]["is_over_budget"] is True  # 400 spent > 350 budget
