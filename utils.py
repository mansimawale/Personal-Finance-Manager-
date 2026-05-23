"""
utils.py - Utility functions and input validation
Personal Finance Manager
"""

from datetime import datetime
from expense import VALID_CATEGORIES


def clear_screen():
    """Clear the terminal screen."""
    import os
    os.system("cls" if os.name == "nt" else "clear")


def print_header(title="PERSONAL FINANCE MANAGER"):
    """Print a formatted header."""
    width = 50
    print("=" * width)
    print(f"{'💰  ' + title + '  💰':^{width}}")
    print("=" * width)


def print_divider(char="-", width=50):
    print(char * width)


def get_valid_amount():
    """Prompt user for a valid positive amount."""
    while True:
        try:
            amount = input("  Enter amount (₹): ").strip()
            val = float(amount)
            if val <= 0:
                print("  ⚠️  Amount must be greater than 0.")
                continue
            return val
        except ValueError:
            print("  ⚠️  Please enter a valid number.")


def get_valid_category():
    """Prompt user to choose a valid category."""
    print("  Categories:")
    for i, cat in enumerate(VALID_CATEGORIES, 1):
        print(f"    {i}. {cat}")
    while True:
        choice = input("  Enter category number or name: ").strip()
        # Accept number
        if choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(VALID_CATEGORIES):
                return VALID_CATEGORIES[idx]
        # Accept name (case-insensitive)
        for cat in VALID_CATEGORIES:
            if cat.lower() == choice.lower():
                return cat
        print(f"  ⚠️  Invalid category. Choose 1-{len(VALID_CATEGORIES)} or type the name.")


def get_valid_date(prompt="  Enter date (YYYY-MM-DD) [or press Enter for today]: "):
    """Prompt user for a valid date string."""
    while True:
        date_str = input(prompt).strip()
        if date_str == "":
            return datetime.now().strftime("%Y-%m-%d")
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
            return date_str
        except ValueError:
            print("  ⚠️  Invalid date format. Use YYYY-MM-DD.")


def get_valid_description():
    """Prompt user for a non-empty description."""
    while True:
        desc = input("  Enter description: ").strip()
        if desc:
            return desc
        print("  ⚠️  Description cannot be empty.")


def get_month_year():
    """Prompt user for month and year, return (month_int, year_int)."""
    while True:
        val = input("  Enter month (MM): ").strip()
        if val.isdigit() and 1 <= int(val) <= 12:
            month = int(val)
            break
        print("  ⚠️  Enter a valid month (01–12).")
    while True:
        val = input("  Enter year (YYYY): ").strip()
        if val.isdigit() and len(val) == 4:
            year = int(val)
            break
        print("  ⚠️  Enter a valid 4-digit year.")
    return month, year


def format_currency(amount):
    """Format a number as Indian Rupee string."""
    return f"₹{amount:,.2f}"


def press_enter():
    input("\n  Press Enter to continue...")


def get_search_keyword():
    """Prompt user for a search keyword."""
    return input("  Enter keyword to search: ").strip().lower()
