"""Day 015: Phase 1 Capstone Project

Student Exercise Skeleton
Complete the TODO sections below. Use pytest to check your solutions:
    pytest day_001_to_015_basics/day_015_phase1_capstone_finance_tracker/test_solution.py -v
"""

from __future__ import annotations

import argparse
from typing import Any


class FinanceError(Exception):
    """Base exception for personal finance tracker."""


class InvalidTransactionError(FinanceError):
    """Raised when a transaction payload contains invalid data."""


def format_currency(amount: float) -> str:
    """Format float into localized currency string (e.g. '$1,250.00')."""
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def create_transaction(
    tx_type: str,
    amount: float,
    category: str,
    description: str,
    /,
    *,
    tags: set[str] | list[str] | None = None,
    date_iso: str | None = None,
    tx_id: int | None = None,
) -> dict[str, Any]:
    """Construct and validate a financial transaction record.

    Requirements:
    - `tx_type`, `amount`, `category`, and `description` must be POSITIONAL-ONLY.
    - `tags`, `date_iso`, and `tx_id` must be KEYWORD-ONLY.
    - Validate that `tx_type` is 'income' or 'expense' (case-insensitive).
    - Validate that `amount` is a strictly positive float.
    - Return dict: {"id": tx_id, "type": str, "amount": float, "category": str, "description": str, "tags": list[str], "date": str}.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def compute_financial_analytics(
    transactions: list[dict[str, Any]],
    budgets: dict[str, float] | None = None,
) -> dict[str, Any]:
    """Compute aggregated finance metrics across all transactions.

    Requirements:
    - total_income: Sum of all income transactions.
    - total_expenses: Sum of all expense transactions.
    - net_savings = total_income - total_expenses.
    - savings_rate_pct = (net_savings / total_income * 100) if total_income > 0 else 0.0.
    - category_spending: Dict mapping each expense category to total spent.
    - Return summary dictionary.
    """
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")


def create_cli_parser() -> argparse.ArgumentParser:
    """Build root CLI parser and subparsers for 'add', 'list', and 'summary'."""
    # TODO: Implement this function
    raise NotImplementedError("Exercise not yet implemented. Complete TODO in exercises.py")
