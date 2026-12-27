"""Simple command-line interface for ExpenseTracker."""

import argparse
from typing import List, Optional

from .tracker import ExpenseTracker


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Summarize personal expenses.")
    parser.add_argument(
        "entries",
        nargs="+",
        help="Expense entries in the format title:amount:category",
    )
    parser.add_argument(
        "--budget",
        type=float,
        default=None,
        help="Optional spending limit to check against total",
    )
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    tracker = ExpenseTracker(budget_limit=args.budget)
    for raw in args.entries:
        title, amount_str, category = raw.split(":")
        tracker.add_expense(title, float(amount_str), category)
    print(f"Total: {tracker.total_spent():.2f}")
    if tracker.is_over_budget():
        print("Warning: Over budget")
        return 1
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
