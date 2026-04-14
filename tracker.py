"""
tracker.py - Core business logic for the Finance Tracker.
The FinanceTracker class manages all transactions: adding, deleting,
querying, summarizing, and persisting data to a JSON file.
"""

import csv
import json
import os
from datetime import datetime
from typing import Optional

from models import Transaction


class FinanceTracker:
    """
    Manages the collection of transactions and all operations on them.
    Automatically loads data from disk on startup and saves after every change.
    """

    DATA_FILE = "data/transactions.json"

    INCOME_CATEGORIES = ["salary", "freelance", "investment", "gift", "other"]
    EXPENSE_CATEGORIES = [
        "food", "transport", "housing", "entertainment",
        "health", "shopping", "utilities", "other",
    ]

    def __init__(self):
        self.transactions: list[Transaction] = []
        self._ensure_data_dir()
        self.load()

    # ------------------------------------------------------------------ #
    # Persistence
    # ------------------------------------------------------------------ #

    def _ensure_data_dir(self) -> None:
        """Create the data/ directory if it doesn't exist yet."""
        os.makedirs("data", exist_ok=True)

    def save(self) -> None:
        """Write all transactions to the JSON file."""
        with open(self.DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(
                [t.to_dict() for t in self.transactions],
                f,
                indent=2,
                ensure_ascii=False,
            )

    def load(self) -> None:
        """Load transactions from the JSON file (if it exists)."""
        if not os.path.exists(self.DATA_FILE):
            return
        with open(self.DATA_FILE, encoding="utf-8") as f:
            raw = json.load(f)
        self.transactions = [Transaction.from_dict(item) for item in raw]

    # ------------------------------------------------------------------ #
    # CRUD Operations
    # ------------------------------------------------------------------ #

    def add_transaction(
        self,
        type_: str,
        amount: float,
        category: str,
        description: str,
        date: Optional[str] = None,
    ) -> Transaction:
        """
        Create and persist a new transaction.
        Uses today's date if none is supplied.
        """
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")

        transaction = Transaction(
            type=type_,
            amount=amount,
            category=category,
            description=description,
            date=date,
        )
        self.transactions.append(transaction)
        self.save()
        return transaction

    def delete_transaction(self, transaction_id: str) -> bool:
        """
        Remove a transaction by its short ID.
        Returns True if found and deleted, False otherwise.
        """
        for i, t in enumerate(self.transactions):
            if t.id == transaction_id:
                self.transactions.pop(i)
                self.save()
                return True
        return False

    # ------------------------------------------------------------------ #
    # Queries
    # ------------------------------------------------------------------ #

    def get_all(
        self,
        type_filter: Optional[str] = None,
        category_filter: Optional[str] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
    ) -> list[Transaction]:
        """
        Return transactions with optional filtering by type, category, or date range.
        Results are sorted newest-first.
        """
        results = self.transactions

        if type_filter:
            results = [t for t in results if t.type == type_filter]

        if category_filter:
            results = [
                t for t in results
                if t.category.lower() == category_filter.lower()
            ]

        if start_date:
            results = [t for t in results if t.date >= start_date]

        if end_date:
            results = [t for t in results if t.date <= end_date]

        return sorted(results, key=lambda t: t.date, reverse=True)

    def get_summary(self) -> dict:
        """
        Calculate and return high-level financial statistics.
        Returns a dict with total income, total expenses, balance, and count.
        """
        total_income = sum(
            t.amount for t in self.transactions if t.type == "income"
        )
        total_expenses = sum(
            t.amount for t in self.transactions if t.type == "expense"
        )
        return {
            "total_income": total_income,
            "total_expenses": total_expenses,
            "balance": total_income - total_expenses,
            "transaction_count": len(self.transactions),
        }

    def get_by_category(self) -> dict:
        """
        Group totals by category across income and expenses.
        Returns: { "food": {"income": 0.0, "expense": 45.50}, ... }
        """
        breakdown: dict = {}
        for t in self.transactions:
            if t.category not in breakdown:
                breakdown[t.category] = {"income": 0.0, "expense": 0.0}
            breakdown[t.category][t.type] += t.amount
        return breakdown

    # ------------------------------------------------------------------ #
    # Export
    # ------------------------------------------------------------------ #

    def export_to_csv(self, filename: str = "export.csv") -> str:
        """
        Export all transactions to a CSV file.
        Returns the filename written to.
        """
        fieldnames = ["id", "type", "amount", "category", "description", "date"]
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for t in sorted(self.transactions, key=lambda t: t.date):
                writer.writerow(t.to_dict())
        return filename
