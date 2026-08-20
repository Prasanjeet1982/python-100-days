"""Day 015: Phase 1 Capstone Project

Reference Implementation: Personal Finance & Expense Analytics CLI Tracker
A complete production CLI application synthesizing all Phase 1 foundations:
Type safety, pattern matching, dict/set indexing, closures, comprehensions,
custom error handling, Pathlib JSON persistence, stats analytics, and Rich UI.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

DEFAULT_DB_PATH: Path = Path("./finance_ledger.json")


# ---------------------------------------------------------------------------
# Domain Exceptions
# ---------------------------------------------------------------------------


class FinanceError(Exception):
    """Base exception for personal finance tracker."""


class InvalidTransactionError(FinanceError):
    """Raised when a transaction payload contains invalid data."""


# ---------------------------------------------------------------------------
# Data Models & Pure Helpers
# ---------------------------------------------------------------------------


def format_currency(amount: float) -> str:
    """Format float into localized currency string."""
    return f"${amount:,.2f}"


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

    Args:
        tx_type: Positional-only 'income' or 'expense'.
        amount: Positional-only positive amount.
        category: Positional-only expense/income category.
        description: Positional-only memo description.
        tags: Keyword-only list or set of tags.
        date_iso: Keyword-only ISO 8601 date string.
        tx_id: Optional explicit ID.

    Returns:
        Validated transaction dictionary.

    Raises:
        InvalidTransactionError: If inputs violate business constraints.
    """
    clean_type = tx_type.strip().lower()
    if clean_type not in ("income", "expense"):
        raise InvalidTransactionError(f"Invalid transaction type: '{tx_type}'. Must be 'income' or 'expense'.")

    try:
        amt = float(amount)
        if amt <= 0:
            raise InvalidTransactionError("Transaction amount must be strictly positive.")
    except (ValueError, TypeError) as err:
        raise InvalidTransactionError(f"Invalid numerical amount: '{amount}'") from err

    clean_category = category.strip().title() or "General"
    clean_desc = description.strip() or "No description"
    clean_tags = sorted(list({t.strip().lower() for t in (tags or []) if t.strip()}))
    tx_date = date_iso or datetime.now(timezone.utc).strftime("%Y-%m-%d")

    return {
        "id": tx_id,
        "type": clean_type,
        "amount": round(amt, 2),
        "category": clean_category,
        "description": clean_desc,
        "tags": clean_tags,
        "date": tx_date,
    }


# ---------------------------------------------------------------------------
# Analytics Engine
# ---------------------------------------------------------------------------


def compute_financial_analytics(
    transactions: list[dict[str, Any]],
    budgets: dict[str, float] | None = None,
) -> dict[str, Any]:
    """Compute aggregated finance metrics across all transactions.

    Uses list and dict comprehensions and generator expressions.

    Args:
        transactions: List of transaction records.
        budgets: Optional category budget limits map.

    Returns:
        Dictionary containing totals, net savings, category breakdowns, and budget alerts.
    """
    budgets = budgets or {}

    total_income = sum(t["amount"] for t in transactions if t.get("type") == "income")
    total_expenses = sum(t["amount"] for t in transactions if t.get("type") == "expense")
    net_savings = total_income - total_expenses
    savings_rate = (net_savings / total_income * 100.0) if total_income > 0 else 0.0

    # Category breakdown via dict comprehension
    expense_txs = [t for t in transactions if t.get("type") == "expense"]
    categories = {t["category"] for t in expense_txs}

    category_spending = {
        cat: round(sum(t["amount"] for t in expense_txs if t["category"] == cat), 2)
        for cat in categories
    }

    # Budget comparisons
    budget_status: dict[str, dict[str, Any]] = {}
    for cat, spent in category_spending.items():
        limit = budgets.get(cat)
        budget_status[cat] = {
            "spent": spent,
            "budget": limit,
            "is_over_budget": (spent > limit) if limit is not None else False,
            "remaining": (round(limit - spent, 2)) if limit is not None else None,
        }

    return {
        "total_income": round(total_income, 2),
        "total_expenses": round(total_expenses, 2),
        "net_savings": round(net_savings, 2),
        "savings_rate_pct": round(savings_rate, 2),
        "total_transactions": len(transactions),
        "category_spending": category_spending,
        "budget_status": budget_status,
    }


# ---------------------------------------------------------------------------
# Persistence & Database Helpers
# ---------------------------------------------------------------------------


def load_database(path: Path = DEFAULT_DB_PATH) -> dict[str, Any]:
    """Load transactions and budgets from JSON storage file."""
    if not path.exists():
        return {"transactions": [], "budgets": {}}
    try:
        content = path.read_text(encoding="utf-8")
        data = json.loads(content) if content.strip() else {}
        return {
            "transactions": data.get("transactions", []),
            "budgets": data.get("budgets", {}),
        }
    except (json.JSONDecodeError, OSError):
        return {"transactions": [], "budgets": {}}


def save_database(data: dict[str, Any], path: Path = DEFAULT_DB_PATH) -> None:
    """Save database dictionary to JSON file."""
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")


# ---------------------------------------------------------------------------
# Rich UI Views
# ---------------------------------------------------------------------------


def render_transactions_table(transactions: list[dict[str, Any]]) -> Table:
    """Construct a formatted Rich Table of transactions."""
    table = Table(title="📜  Financial Transactions Ledger", header_style="bold magenta", border_style="cyan")
    table.add_column("ID", justify="right", width=5)
    table.add_column("Date", width=12)
    table.add_column("Type", justify="center", width=10)
    table.add_column("Category", width=15)
    table.add_column("Amount", justify="right", width=14)
    table.add_column("Tags", style="dim", width=20)
    table.add_column("Description")

    for t in transactions:
        is_income = t.get("type") == "income"
        type_style = "bold green" if is_income else "bold red"
        amt_str = f"+{format_currency(t['amount'])}" if is_income else f"-{format_currency(t['amount'])}"
        tags_str = ", ".join(t.get("tags", [])) or "-"

        table.add_row(
            str(t.get("id", "-")),
            t.get("date", "N/A"),
            f"[{type_style}]{t.get('type', 'N/A').upper()}[/{type_style}]",
            t.get("category", "General"),
            f"[{type_style}]{amt_str}[/{type_style}]",
            tags_str,
            t.get("description", ""),
        )

    return table


def render_summary_panel(analytics: dict[str, Any]) -> Panel:
    """Construct a stylized summary panel."""
    income_str = format_currency(analytics["total_income"])
    expense_str = format_currency(analytics["total_expenses"])
    net_str = format_currency(analytics["net_savings"])
    net_color = "bold green" if analytics["net_savings"] >= 0 else "bold red"

    lines = [
        f"💰 Total Income   : [bold green]{income_str}[/bold green]",
        f"💸 Total Expenses : [bold red]{expense_str}[/bold red]",
        f"📈 Net Savings    : [{net_color}]{net_str}[/{net_color}] ({analytics['savings_rate_pct']}% savings rate)",
        f"📊 Total Records  : {analytics['total_transactions']}",
    ]
    return Panel("\n".join(lines), title="Monthly Financial Analytics Overview", border_style="green")


# ---------------------------------------------------------------------------
# CLI Argument Parser & Entrypoint
# ---------------------------------------------------------------------------


def create_cli_parser() -> argparse.ArgumentParser:
    """Build root CLI parser and subparsers."""
    parser = argparse.ArgumentParser(
        prog="finance",
        description="💼 Phase 1 Capstone: Personal Finance & Expense Analytics Tracker",
    )
    subparsers = parser.add_subparsers(dest="command", required=True, help="Action commands")

    # Command: add
    add_p = subparsers.add_parser("add", help="Add income or expense transaction")
    add_p.add_argument("type", choices=["income", "expense"], help="Transaction type")
    add_p.add_argument("amount", type=float, help="Transaction amount in USD")
    add_p.add_argument("-c", "--category", default="General", help="Category (e.g. Food, Tech, Salary)")
    add_p.add_argument("-d", "--description", default="", help="Memo description")
    add_p.add_argument("-t", "--tags", nargs="*", default=[], help="Optional relationship tags")

    # Command: list
    list_p = subparsers.add_parser("list", help="List transactions")
    list_p.add_argument("-c", "--category", default=None, help="Filter by category")

    # Command: summary
    subparsers.add_parser("summary", help="Show financial summary analytics")

    return parser


def main(argv: list[str] | None = None) -> int:
    """Application CLI execution entrypoint."""
    console = Console()
    parser = create_cli_parser()
    args = parser.parse_args(argv)
    db = load_database()
    transactions = db["transactions"]

    if args.command == "add":
        next_id = max((t.get("id", 0) for t in transactions), default=0) + 1
        tx = create_transaction(
            args.type,
            args.amount,
            args.category,
            args.description,
            tags=args.tags,
            tx_id=next_id,
        )
        transactions.append(tx)
        save_database(db)
        console.print(f"\n✅ [bold green]Recorded transaction #{tx['id']}[/bold green]: {tx['type'].upper()} {format_currency(tx['amount'])} ({tx['category']})\n")
        return 0

    elif args.command == "list":
        filtered = transactions
        if args.category:
            cat_clean = args.category.strip().lower()
            filtered = [t for t in filtered if t.get("category", "").lower() == cat_clean]

        console.print()
        console.print(render_transactions_table(filtered))
        console.print()
        return 0

    elif args.command == "summary":
        analytics = compute_financial_analytics(transactions, db.get("budgets"))
        console.print()
        console.print(render_summary_panel(analytics))
        console.print()
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())
