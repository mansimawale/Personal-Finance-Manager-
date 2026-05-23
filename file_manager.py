"""
file_manager.py - CSV read/write and backup operations
Personal Finance Manager
"""

import csv
import os
import shutil
from datetime import datetime
from expense import Expense

DATA_FILE = "data/expenses.csv"
BACKUP_DIR = "data/backups/"
FIELDNAMES = ["date", "category", "amount", "description"]


def ensure_dirs():
    """Ensure required directories exist."""
    os.makedirs("data", exist_ok=True)
    os.makedirs(BACKUP_DIR, exist_ok=True)
    os.makedirs("reports", exist_ok=True)


def load_expenses():
    """Load all expenses from CSV file. Returns a list of Expense objects."""
    ensure_dirs()
    expenses = []
    if not os.path.exists(DATA_FILE):
        return expenses
    try:
        with open(DATA_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    expense = Expense(
                        amount=row["amount"],
                        category=row["category"],
                        date=row["date"],
                        description=row["description"]
                    )
                    expenses.append(expense)
                except (KeyError, ValueError):
                    continue  # Skip malformed rows
    except Exception as e:
        print(f"⚠️  Warning: Could not read data file. ({e})")
    return expenses


def save_expenses(expenses):
    """Save all expenses to CSV file."""
    ensure_dirs()
    try:
        with open(DATA_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()
            for expense in expenses:
                writer.writerow(expense.to_dict())
        return True
    except Exception as e:
        print(f"❌ Error saving data: {e}")
        return False


def backup_data():
    """Create a timestamped backup of the expenses CSV."""
    ensure_dirs()
    if not os.path.exists(DATA_FILE):
        print("⚠️  No data file found to backup.")
        return False
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = os.path.join(BACKUP_DIR, f"expenses_backup_{timestamp}.csv")
    try:
        shutil.copy2(DATA_FILE, backup_path)
        print(f"✅ Backup created: {backup_path}")
        return True
    except Exception as e:
        print(f"❌ Backup failed: {e}")
        return False


def restore_data():
    """Restore data from the most recent backup."""
    ensure_dirs()
    backups = sorted(
        [f for f in os.listdir(BACKUP_DIR) if f.endswith(".csv")],
        reverse=True
    )
    if not backups:
        print("⚠️  No backups found.")
        return False
    latest = os.path.join(BACKUP_DIR, backups[0])
    try:
        shutil.copy2(latest, DATA_FILE)
        print(f"✅ Data restored from: {latest}")
        return True
    except Exception as e:
        print(f"❌ Restore failed: {e}")
        return False


def list_backups():
    """List all available backup files."""
    ensure_dirs()
    backups = sorted(
        [f for f in os.listdir(BACKUP_DIR) if f.endswith(".csv")],
        reverse=True
    )
    return backups
