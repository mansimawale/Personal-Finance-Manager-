"""
main.py - Entry point for Personal Finance Manager
Run this file to start the application.

Usage:
    python main.py

Requirements:
    - Python 3.7+
    - No external libraries required (uses only standard library)
"""

import sys
from file_manager import load_expenses, ensure_dirs
from menu import run_menu


def main():
    """Application entry point."""
    ensure_dirs()
    print("\n  🔄 Loading expense data...")
    expenses = load_expenses()
    print(f"  ✅ Loaded {len(expenses)} expense(s).\n")

    try:
        run_menu(expenses)
    except KeyboardInterrupt:
        print("\n\n  ⚠️  Application interrupted. Data saved. Goodbye!\n")
        sys.exit(0)


if __name__ == "__main__":
    main()
