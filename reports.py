"""
reports.py - Report generation and analysis
Personal Finance Manager
"""

from collections import defaultdict
from datetime import datetime
from utils import print_header, print_divider, format_currency
from expense import VALID_CATEGORIES
import os

REPORTS_DIR = "reports/"


def category_summary(expenses):
    """Return a dict of {category: total_amount}."""
    summary = defaultdict(float)
    for e in expenses:
        summary[e.category] += e.amount
    return dict(summary)


def monthly_summary(expenses, month, year):
    """Return expenses filtered for a given month/year."""
    return [
        e for e in expenses
        if e.date.startswith(f"{year:04d}-{month:02d}")
    ]


def print_all_expenses(expenses):
    """Print all expenses in a formatted table."""
    print_header("ALL EXPENSES")
    if not expenses:
        print("\n  📭 No expenses recorded yet.\n")
        return
    print(f"\n  {'Date':<12} {'Category':<15} {'Amount':>12}  {'Description'}")
    print_divider()
    total = 0.0
    for e in expenses:
        print(f"  {e.date:<12} {e.category:<15} {format_currency(e.amount):>12}  {e.description}")
        total += e.amount
    print_divider()
    print(f"  {'TOTAL':<28} {format_currency(total):>12}")
    print(f"\n  Total entries: {len(expenses)}\n")


def print_category_summary(expenses):
    """Print category-wise expense summary."""
    print_header("CATEGORY-WISE SUMMARY")
    if not expenses:
        print("\n  📭 No expenses recorded yet.\n")
        return
    summary = category_summary(expenses)
    total = sum(expenses_total := [e.amount for e in expenses])
    print(f"\n  {'Category':<20} {'Total':>12}  {'% of Total':>10}")
    print_divider()
    for cat in VALID_CATEGORIES:
        amt = summary.get(cat, 0.0)
        pct = (amt / total * 100) if total > 0 else 0
        bar = "█" * int(pct / 5)  # Simple ASCII bar
        print(f"  {cat:<20} {format_currency(amt):>12}  {pct:>9.1f}%  {bar}")
    print_divider()
    print(f"  {'GRAND TOTAL':<20} {format_currency(total):>12}\n")


def print_monthly_report(expenses, month, year):
    """Print report for a specific month."""
    filtered = monthly_summary(expenses, month, year)
    month_name = datetime(year, month, 1).strftime("%B %Y")
    print_header(f"REPORT: {month_name}")
    if not filtered:
        print(f"\n  📭 No expenses found for {month_name}.\n")
        return
    print(f"\n  {'Date':<12} {'Category':<15} {'Amount':>12}  {'Description'}")
    print_divider()
    total = 0.0
    for e in filtered:
        print(f"  {e.date:<12} {e.category:<15} {format_currency(e.amount):>12}  {e.description}")
        total += e.amount
    print_divider()
    print(f"  {'TOTAL':<28} {format_currency(total):>12}")
    avg = total / len(filtered)
    max_exp = max(filtered, key=lambda x: x.amount)
    min_exp = min(filtered, key=lambda x: x.amount)
    print(f"\n  📊 Statistics for {month_name}:")
    print(f"     Entries    : {len(filtered)}")
    print(f"     Average    : {format_currency(avg)}")
    print(f"     Highest    : {format_currency(max_exp.amount)} ({max_exp.description})")
    print(f"     Lowest     : {format_currency(min_exp.amount)} ({min_exp.description})\n")


def search_expenses(expenses, keyword):
    """Search expenses by keyword in description or category."""
    results = [
        e for e in expenses
        if keyword in e.description.lower() or keyword in e.category.lower()
    ]
    print_header(f"SEARCH: '{keyword}'")
    if not results:
        print(f"\n  🔍 No results found for '{keyword}'.\n")
        return
    print(f"\n  Found {len(results)} result(s):\n")
    print(f"  {'Date':<12} {'Category':<15} {'Amount':>12}  {'Description'}")
    print_divider()
    total = 0.0
    for e in results:
        print(f"  {e.date:<12} {e.category:<15} {format_currency(e.amount):>12}  {e.description}")
        total += e.amount
    print_divider()
    print(f"  {'TOTAL':<28} {format_currency(total):>12}\n")


def export_report_to_file(expenses, month, year):
    """Export monthly report to a text file."""
    os.makedirs(REPORTS_DIR, exist_ok=True)
    filtered = monthly_summary(expenses, month, year)
    month_name = datetime(year, month, 1).strftime("%B_%Y")
    filename = os.path.join(REPORTS_DIR, f"report_{month_name}.txt")
    total = sum(e.amount for e in filtered)
    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"Personal Finance Manager - Report: {month_name}\n")
            f.write("=" * 60 + "\n\n")
            f.write(f"{'Date':<12} {'Category':<15} {'Amount':>12}  Description\n")
            f.write("-" * 60 + "\n")
            for e in filtered:
                f.write(f"{e.date:<12} {e.category:<15} {e.amount:>12.2f}  {e.description}\n")
            f.write("-" * 60 + "\n")
            f.write(f"{'TOTAL':<28} {total:>12.2f}\n")
            f.write(f"\nEntries: {len(filtered)}\n")
        print(f"  ✅ Report exported to: {filename}\n")
        return filename
    except Exception as ex:
        print(f"  ❌ Export failed: {ex}\n")
        return None
