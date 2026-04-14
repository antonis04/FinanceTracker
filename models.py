"""
models.py - Data models for the Finance Tracker.
Defines the Transaction dataclass used throughout the application.
"""

from dataclasses import dataclass, field
from datetime import datetime
import uuid


@dataclass
class Transaction:
    """Represents a single financial transaction (income or expense)."""

    type: str           # "income" or "expense"
    amount: float       # Positive number
    category: str       # e.g. "food", "salary"
    description: str    # Free-text note
    date: str           # ISO format: "YYYY-MM-DD"
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])

    def __post_init__(self):
        """Validate fields after initialization."""
        if self.type not in ("income", "expense"):
            raise ValueError(f"Invalid type '{self.type}'. Must be 'income' or 'expense'.")
        if self.amount <= 0:
            raise ValueError("Amount must be a positive number.")
        try:
            datetime.strptime(self.date, "%Y-%m-%d")
        except ValueError:
            raise ValueError(f"Invalid date '{self.date}'. Use YYYY-MM-DD format.")

    def to_dict(self) -> dict:
        """Serialize this transaction to a plain dictionary (for JSON storage)."""
        return {
            "id": self.id,
            "type": self.type,
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "date": self.date,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Transaction":
        """Deserialize a Transaction from a dictionary (loaded from JSON)."""
        return cls(
            id=data["id"],
            type=data["type"],
            amount=data["amount"],
            category=data["category"],
            description=data["description"],
            date=data["date"],
        )
