# Day 015: Phase 1 Capstone — Personal Finance & Expense Analytics CLI Tracker

## Capstone Overview
Congratulations on reaching Day 015! Today's capstone project brings together all fundamental concepts mastered across Phase 1 into a complete, production-grade command-line financial tracking application.

### Synthesized Concepts:
1. **Types & Formatting (Days 1 & 8)**: Strict typing, currency formatting specifiers, text alignment.
2. **Control Flow & Pattern Matching (Day 2)**: Transaction classification and budget threshold logic.
3. **Sequences, Dictionaries & Sets (Days 3 & 4)**: Inverted tag indexing, multi-category aggregation.
4. **Function Signatures & Closures (Days 5 & 6)**: Positional/keyword contracts, stateful ledger closures.
5. **Comprehensions & Generators (Day 7)**: Fast analytical aggregation across transactions.
6. **Error Handling (Day 9)**: Custom domain exceptions (`FinancialValidationError`, `BudgetExceededWarning`).
7. **Pathlib & JSON Persistence (Day 10)**: Safe atomic file reading/writing.
8. **Modules & Statistics (Day 11)**: Summary metrics (mean expense, max expense, variance).
9. **Datetime & ISO 8601 (Day 12)**: Accurate transaction timestamps and monthly filtering.
10. **Argparse & Rich UI (Days 13 & 14)**: Multi-command CLI (`add`, `list`, `summary`, `budget`) with stylized Rich tables.

---

## Capstone Requirements

1. **Transaction Ingestion**: Add income and expense entries with amount, category, tags, and date.
2. **Category Budgets**: Set category budget limits and flag over-budget categories.
3. **Analytics Engine**: Compute total income, total expenses, net savings, average transaction amount, and category breakdowns.
4. **Persistence**: Store and load transactions reliably in JSON format.
5. **Rich CLI Experience**: Render itemized tables and summary panels with color-coded alerts.

---

## Getting Started

1. Open `exercises.py` and solve the capstone milestone `TODO`s.
2. Run the test suite:
   ```bash
   pytest day_001_to_015_basics/day_015_phase1_capstone_finance_tracker/test_solution.py -v
   ```
3. Launch the full CLI application:
   ```bash
   python day_001_to_015_basics/day_015_phase1_capstone_finance_tracker/main.py --help
   ```
