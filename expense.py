"""
expense.py - Expense class definition
Personal Finance Manager
"""

from datetime import datetime

VALID_CATEGORIES = ["Food", "Transport", "Entertainment", "Shopping", "Health", "Utilities", "Education", "Other"]


class Expense:
    """Represents a single expense entry."""

    def __init__(self, amount, category, date, description):
        self.amount = float(amount)
        self.category = category
        self.date = date  # String format: YYYY-MM-DD
        self.description = description

    def __str__(self):
        return f"{self.date} | {self.category:<15} | ₹{self.amount:>10.2f} | {self.description}"

    def to_dict(self):
        """Convert expense to dictionary for easy access."""
        return {
            "date": self.date,
            "category": self.category,
            "amount": self.amount,
            "description": self.description
        }

    @staticmethod
    def from_dict(data):
        """Create an Expense object from a dictionary."""
        return Expense(
            amount=data["amount"],
            category=data["category"],
            date=data["date"],
            description=data["description"]
        )

    @staticmethod
    def validate(amount, category, date, description):
        """Validate expense fields. Returns (is_valid, error_message)."""
        # Validate amount
        try:
            amt = float(amount)
            if amt <= 0:
                return False, "Amount must be a positive number."
        except ValueError:
            return False, "Amount must be a valid number."

        # Validate category
        if category not in VALID_CATEGORIES:
            return False, f"Category must be one of: {', '.join(VALID_CATEGORIES)}"

        # Validate date
        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            return False, "Date must be in YYYY-MM-DD format."

        # Validate description
        if not description.strip():
            return False, "Description cannot be empty."

        return True, ""
