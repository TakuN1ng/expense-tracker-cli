"""Core logic for storing and summarizing personal expenses."""

from dataclasses import dataclass
from typing import Dict, List, Optional
import os


@dataclass
class Expense:
    """Represents a single expense record."""

    title: str
    amount: float
    category: str = "general"


class ExpenseTracker:
    """In-memory tracker for personal expenses."""

    def __init__(self, budget_limit: Optional[float] = None) -> None:
        self.budget_limit = budget_limit
        self._items: List[Expense] = []

    def add_expense(self, title: str, amount: float, category: str = "general") -> Expense:
        if not title.strip():
            raise ValueError("Title cannot be empty")
        if amount <= 0:
            raise ValueError("Amount must be positive")
        expense = Expense(title=title.strip(), amount=round(amount, 2), category=category.strip().lower())
        self._items.append(expense)
        return expense

    def total_spent(self) -> float:
        total=sum(item.amount for item in self._items)
        return  round(total, 2)

    def list_expenses(self) -> List[Expense]:
        return list(self._items)

    def filter_by_category(self, category: str) -> List[Expense]:
        target = category.strip().lower()
        return [item for item in self._items if item.category == target]

    def summary_by_category(self) -> Dict[str, float]:
        totals: Dict[str, float] = {}
        for item in self._items:
            totals[item.category] = round(totals.get(item.category, 0.0) + item.amount, 2)
        return totals

    def is_over_budget(self) -> bool:
        if self.budget_limit is None:
            return False
        return self.total_spent() > self.budget_limit