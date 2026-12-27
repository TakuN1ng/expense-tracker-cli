"""Core logic for storing and summarizing personal expenses."""

from dataclasses import dataclass
from typing import Dict, List, Optional


@dataclass
class Expense:
    """Represents a single expense record.

    Attributes:
        title: Short description of the expense.
        amount: Positive monetary amount rounded to two decimal places.
        category: Normalized lowercase category label.
    """

    title: str
    amount: float
    category: str = "general"


class ExpenseTracker:
    """In-memory tracker for personal expenses.

    Supports recording expenses, filtering by category, computing totals,
    and checking whether spending exceeds an optional budget limit.
    """

    def __init__(self, budget_limit: Optional[float] = None) -> None:
        """Initialize the tracker with an optional budget limit.

        Args:
            budget_limit: Maximum allowed spending total, or None for no limit.
        """
        self.budget_limit = budget_limit
        self._items: List[Expense] = []

    def add_expense(
        self, title: str, amount: float, category: str = "general"
    ) -> Expense:
        """Validate and append a new expense record.

        Args:
            title: Non-empty description of the expense.
            amount: Strictly positive expense amount.
            category: Category name (stored stripped and lowercased).

        Returns:
            The created Expense instance.

        Raises:
            ValueError: If title is blank or amount is not positive.
        """
        if not title.strip():
            raise ValueError("Title cannot be empty")
        if amount <= 0:
            raise ValueError("Amount must be positive")
        expense = Expense(
            title=title.strip(),
            amount=round(amount, 2),
            category=category.strip().lower(),
        )
        self._items.append(expense)
        return expense

    def total_spent(self) -> float:
        """Return the sum of all recorded expenses rounded to two decimals."""
        total = sum(item.amount for item in self._items)
        return round(total, 2)

    def list_expenses(self) -> List[Expense]:
        """Return a shallow copy of all recorded expenses."""
        return list(self._items)

    def filter_by_category(self, category: str) -> List[Expense]:
        """Return all expenses matching the given category (case-insensitive)."""
        target = category.strip().lower()
        return [item for item in self._items if item.category == target]

    def summary_by_category(self) -> Dict[str, float]:
        """Aggregate total spending per category."""
        totals: Dict[str, float] = {}
        for item in self._items:
            current = totals.get(item.category, 0.0)
            totals[item.category] = round(current + item.amount, 2)
        return totals

    def is_over_budget(self) -> bool:
        """Return True when total spending strictly exceeds budget_limit."""
        if self.budget_limit is None:
            return False
        return self.total_spent() > self.budget_limit
