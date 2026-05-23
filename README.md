# 💰 Personal Finance Manager

A comprehensive command-line personal finance tracking application built with Python.

## Features

- ➕ Add expenses with category, date, and description
- 📄 View all recorded expenses in a formatted table
- 📊 Category-wise expense summary with visual bars
- 📅 Monthly report with statistics (total, average, highest, lowest)
- 🔍 Search expenses by keyword
- 💾 Backup and restore data
- 📤 Export monthly reports to text files

## Project Structure

```
personal_finance_manager/
│
├── main.py           # Entry point — run this to start the app
├── expense.py        # Expense class and validation logic
├── file_manager.py   # CSV read/write and backup operations
├── menu.py           # CLI menu and user interaction
├── reports.py        # Report generation and analysis
├── utils.py          # Input helpers and utility functions
├── requirements.txt  # Dependencies (none for standard version)
│
├── data/
│   ├── expenses.csv  # Main data file (auto-created)
│   └── backups/      # Backup files (auto-created)
│
└── reports/          # Exported report files (auto-created)
```

## Setup & Installation

### Prerequisites
- Python 3.7 or higher
- No external libraries required!

### Steps

1. **Clone or download** all the `.py` files into a single folder.
2. **Open a terminal** in that folder.
3. **Run the app:**

```bash
python main.py
```

## Usage Guide

### Main Menu Options

| Option | Description |
|--------|-------------|
| 1 | Add a new expense |
| 2 | View all expenses |
| 3 | View category-wise summary |
| 4 | Generate monthly report |
| 5 | Search expenses by keyword |
| 6 | Backup data |
| 7 | Restore from backup |
| 8 | Export monthly report to file |
| 9 | Exit |

### Expense Categories

`Food` | `Transport` | `Entertainment` | `Shopping` | `Health` | `Utilities` | `Education` | `Other`

### Date Format

Always enter dates as `YYYY-MM-DD` (e.g., `2024-01-15`). Press Enter to use today's date.

## Data Storage

- All expenses are saved in `data/expenses.csv` automatically after each entry.
- Backups are stored in `data/backups/` with timestamps.
- Exported reports go to `reports/`.

## Sample Output

```
==================================================
💰       PERSONAL FINANCE MANAGER        💰
==================================================
  📋  MAIN MENU
  ─────────────────────────────────────
  1.  ➕  Add New Expense
  2.  📄  View All Expenses
  ...

  ADD NEW EXPENSE

  Enter amount (₹): 1500
  Categories:
    1. Food
    2. Transport
    ...
  Enter category number or name: 1
  Enter date (YYYY-MM-DD) [or press Enter for today]: 
  Enter description: Grocery shopping

  ✅ Expense added successfully!
  📌 2024-01-15 | Food            |   ₹1,500.00 | Grocery shopping
```

## Error Handling

The app handles:
- Invalid amounts (non-numeric, negative)
- Invalid category inputs
- Wrong date formats
- Empty descriptions
- Missing/corrupted data files

## Author

Built as part of Month 1: Python Programming Mastery project.
