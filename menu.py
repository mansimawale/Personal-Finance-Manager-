"""
menu.py - Command-line interface and menu system
Personal Finance Manager
"""

from expense import Expense
from file_manager import backup_data, restore_data, list_backups, save_expenses
from reports import (
    print_all_expenses, print_category_summary,
    print_monthly_report, search_expenses, export_report_to_file
)
from utils import (
    print_header, print_divider, press_enter,
    get_valid_amount, get_valid_category, get_valid_date,
    get_valid_description, get_month_year, get_search_keyword,
    clear_screen
)


def show_main_menu():
    """Display the main menu and return user's choice."""
    print_header()
    print("""
  📋  MAIN MENU
  ─────────────────────────────────────
  1.  ➕  Add New Expense
  2.  📄  View All Expenses
  3.  📊  View Category-wise Summary
  4.  📅  Generate Monthly Report
  5.  🔍  Search Expenses
  6.  💾  Backup Data
  7.  🔄  Restore Data from Backup
  8.  📤  Export Monthly Report to File
  9.  ❌  Exit
  ─────────────────────────────────────""")
    while True:
        choice = input("  Enter your choice (1-9): ").strip()
        if choice in [str(i) for i in range(1, 10)]:
            return choice
        print("  ⚠️  Invalid choice. Please enter 1–9.")


def add_expense(expenses):
    """Handle adding a new expense."""
    clear_screen()
    print_header("ADD NEW EXPENSE")
    print()
    amount = get_valid_amount()
    category = get_valid_category()
    date = get_valid_date()
    description = get_valid_description()

    new_expense = Expense(amount, category, date, description)
    expenses.append(new_expense)
    if save_expenses(expenses):
        print(f"\n  ✅ Expense added successfully!")
        print(f"  📌 {new_expense}")
    else:
        print("\n  ❌ Failed to save expense.")
    press_enter()


def view_all_expenses(expenses):
    """Display all expenses."""
    clear_screen()
    print_all_expenses(expenses)
    press_enter()


def view_category_summary(expenses):
    """Display category summary."""
    clear_screen()
    print_category_summary(expenses)
    press_enter()


def view_monthly_report(expenses):
    """Prompt month/year and display monthly report."""
    clear_screen()
    print_header("MONTHLY REPORT")
    print()
    month, year = get_month_year()
    clear_screen()
    print_monthly_report(expenses, month, year)
    press_enter()


def search_menu(expenses):
    """Search expenses by keyword."""
    clear_screen()
    print_header("SEARCH EXPENSES")
    print()
    keyword = get_search_keyword()
    clear_screen()
    search_expenses(expenses, keyword)
    press_enter()


def backup_menu():
    """Backup data."""
    clear_screen()
    print_header("BACKUP DATA")
    print()
    backup_data()
    press_enter()


def restore_menu(expenses):
    """Restore data from backup and reload."""
    clear_screen()
    print_header("RESTORE DATA")
    backups = list_backups()
    if not backups:
        print("\n  ⚠️  No backups available.\n")
        press_enter()
        return expenses
    print("\n  Available backups:")
    for i, b in enumerate(backups[:5], 1):
        print(f"    {i}. {b}")
    confirm = input("\n  Restore from most recent backup? (yes/no): ").strip().lower()
    if confirm == "yes":
        if restore_data():
            from file_manager import load_expenses
            expenses = load_expenses()
            print(f"  ✅ {len(expenses)} expenses loaded from backup.")
        else:
            print("  ❌ Restore failed.")
    else:
        print("  ℹ️  Restore cancelled.")
    press_enter()
    return expenses


def export_menu(expenses):
    """Export monthly report to file."""
    clear_screen()
    print_header("EXPORT MONTHLY REPORT")
    print()
    month, year = get_month_year()
    export_report_to_file(expenses, month, year)
    press_enter()


def run_menu(expenses):
    """Main menu loop. Returns updated expenses list."""
    while True:
        clear_screen()
        choice = show_main_menu()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_all_expenses(expenses)
        elif choice == "3":
            view_category_summary(expenses)
        elif choice == "4":
            view_monthly_report(expenses)
        elif choice == "5":
            search_menu(expenses)
        elif choice == "6":
            backup_menu()
        elif choice == "7":
            expenses = restore_menu(expenses)
        elif choice == "8":
            export_menu(expenses)
        elif choice == "9":
            clear_screen()
            print_header()
            print("\n  👋 Thank you for using Personal Finance Manager!")
            print("  💰 Keep tracking, keep saving!\n")
            break

    return expenses
