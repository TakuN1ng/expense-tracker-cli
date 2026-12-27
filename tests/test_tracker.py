"""Unit tests for the expense_tracker package."""

import pytest
from expense_tracker import ExpenseTracker


def test_add_expense_and_total():
    tracker = ExpenseTracker()
    tracker.add_expense("Coffee", 4.5, "Food")
    tracker.add_expense("Bus ticket", 2.25, "transport")

    assert tracker.total_spent() == pytest.approx(6.75)
    assert len(tracker.list_expenses()) == 2


def test_add_expense_validation():
    tracker = ExpenseTracker()

    with pytest.raises(ValueError, match="Title cannot be empty"):
        tracker.add_expense("   ", 5.0)

    with pytest.raises(ValueError, match="Amount must be positive"):
        tracker.add_expense("Snack", 0)