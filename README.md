# Python Expense Tracker

A command-line expense tracking application built in Python to record, update, delete, and view personal expense entries — with persistent file-based storage and spending summaries.

## Features

- **Add / View / Update / Delete** expense entries (description, category, amount, date)
- **File-based storage** — expenses persist between sessions using a local JSON file
- **Input validation & exception handling** — invalid amounts, dates, and menu selections never crash the program
- **Category-wise summary** — total spend grouped by category
- **Monthly summary** — total spend grouped by month

## Tech Used

Python | File Handling (`json`, `os`) | Data Structures (list of dicts, dict aggregation) | Exception Handling (`try`/`except`)

## How to Run

```bash
python3 expense_tracker.py
```

Expenses are saved automatically to `expenses.json` in the same folder, so your data is there next time you run the program.

## Menu Options

```
1. Add Expense
2. View All Expenses
3. Update Expense
4. Delete Expense
5. Category-wise Summary
6. Monthly Summary
7. Exit
```

## Project Structure

```
expense_tracker.py   # main application
expenses.json         # auto-created on first run, stores your data
README.md
```
