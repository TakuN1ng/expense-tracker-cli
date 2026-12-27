"""Unit tests for the expense_tracker package."""

import pytest

from expense_tracker import ExpenseTracker
from expense_tracker.cli import main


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


def test_filter_and_summary_by_category():
    tracker = ExpenseTracker()
    tracker.add_expense("Lunch", 12.0, "Food")
    tracker.add_expense("Dinner", 18.5, "food")
    tracker.add_expense("Subway", 3.25, "Transport")

    food_items = tracker.filter_by_category(" FOOD ")
    assert [item.title for item in food_items] == ["Lunch", "Dinner"]
    assert tracker.summary_by_category() == {
        "food": pytest.approx(30.5),
        "transport": pytest.approx(3.25),
    }


def test_budget_limit_checks():
    no_limit = ExpenseTracker()
    no_limit.add_expense("Book", 25.0, "study")
    assert no_limit.is_over_budget() is False

    limited = ExpenseTracker(budget_limit=20.0)
    limited.add_expense("Book", 15.0, "study")
    assert limited.is_over_budget() is False

    limited.add_expense("Pen", 10.0, "study")
    assert limited.is_over_budget() is True


def test_cli_under_and_over_budget(capsys):
    exit_code = main(["Coffee:4.5:food", "Bus:2.5:transport", "--budget", "10"])
    captured = capsys.readouterr()
    assert exit_code == 0
    assert "Total: 7.00" in captured.out
    assert "Warning" not in captured.out

    exit_code_over = main(["Dinner:25:food", "--budget", "20"])
    captured_over = capsys.readouterr()
    assert exit_code_over == 1
    assert "Total: 25.00" in captured_over.out
    assert "Warning: Over budget" in captured_over.out
