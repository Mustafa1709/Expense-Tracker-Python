import json
import os
from datetime import datetime

FILENAME = "expenses.json"


# FILE HANDLING

def load_expenses():
    """Load expenses from JSON file. Return empty list if file doesn't exist or is corrupted."""
    if not os.path.exists(FILENAME):
        return []
    try:
        with open(FILENAME, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        print("Warning: Could not read expense file. Starting fresh.")
        return []


def save_expenses(expenses):
    """Save the expenses list to the JSON file."""
    try:
        with open(FILENAME, "w") as f:
            json.dump(expenses, f, indent=4)
    except IOError:
        print("Error: Could not save expenses to file.")


# VALIDATION

def validate_amount(value):
    amount = float(value)
    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")
    return amount


def get_valid_amount():
    while True:
        value = input("Enter amount: ").strip()
        try:
            return validate_amount(value)
        except ValueError as e:
            print(f"Invalid amount: {e}. Please try again.")


def validate_date(value):
    parsed = datetime.strptime(value, "%Y-%m-%d")
    return parsed.strftime("%Y-%m-%d")


def get_valid_date():
    while True:
        value = input("Enter date (YYYY-MM-DD): ").strip()
        try:
            return validate_date(value)
        except ValueError:
            print("Invalid date format. Use YYYY-MM-DD, e.g. 2026-08-21.")


def get_valid_int(prompt):
    while True:
        value = input(prompt).strip()
        try:
            return int(value)
        except ValueError:
            print("Please enter a valid whole number.")


def get_valid_menu_choice(valid_choices):
    while True:
        choice = input("Enter your choice: ").strip()
        if choice in valid_choices:
            return choice
        print(f"Invalid choice. Please enter one of {valid_choices}.")


# HELPERS 

def get_new_id(expenses):
    if not expenses:
        return 1
    return max(exp["id"] for exp in expenses) + 1


def find_expense_by_id(expenses, exp_id):
    for exp in expenses:
        if exp["id"] == exp_id:
            return exp
    return None


#  CORE FEATURES

def add_expense(expenses):
    description = input("Enter description: ").strip()
    category = input("Enter category (e.g. Food, Transport, Bills): ").strip()
    amount = get_valid_amount()
    date = get_valid_date()

    new_expense = {
        "id": get_new_id(expenses),
        "description": description,
        "category": category,
        "amount": amount,
        "date": date
    }
    expenses.append(new_expense)
    save_expenses(expenses)
    print(f"Expense added successfully with ID {new_expense['id']}.")


def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return
    print(f"\n{'ID':<5}{'Date':<12}{'Category':<15}{'Description':<20}{'Amount':>10}")
    print("-" * 62)
    for exp in expenses:
        print(f"{exp['id']:<5}{exp['date']:<12}{exp['category']:<15}{exp['description']:<20}{exp['amount']:>10.2f}")


def update_expense(expenses):
    exp_id = get_valid_int("Enter the ID of the expense to update: ")
    expense = find_expense_by_id(expenses, exp_id)

    if not expense:
        print("No expense found with that ID.")
        return

    print("Leave blank to keep current value.")
    new_desc = input(f"Description [{expense['description']}]: ").strip()
    new_cat = input(f"Category [{expense['category']}]: ").strip()
    new_amt = input(f"Amount [{expense['amount']}]: ").strip()
    new_date = input(f"Date [{expense['date']}]: ").strip()

    if new_desc:
        expense["description"] = new_desc
    if new_cat:
        expense["category"] = new_cat
    if new_amt:
        try:
            expense["amount"] = validate_amount(new_amt)
        except ValueError as e:
            print(f"Invalid amount ignored: {e}")
    if new_date:
        try:
            expense["date"] = validate_date(new_date)
        except ValueError:
            print("Invalid date ignored.")

    save_expenses(expenses)
    print("Expense updated successfully.")


def delete_expense(expenses):
    exp_id = get_valid_int("Enter the ID of the expense to delete: ")
    expense = find_expense_by_id(expenses, exp_id)

    if not expense:
        print("No expense found with that ID.")
        return

    confirm = input(f"Delete '{expense['description']}' ({expense['amount']})? (y/n): ").strip().lower()
    if confirm == "y":
        expenses.remove(expense)
        save_expenses(expenses)
        print("Expense deleted.")
    else:
        print("Cancelled.")


# SUMMARIES

def category_summary(expenses):
    if not expenses:
        print("No expenses to summarize.")
        return

    totals = {}
    for exp in expenses:
        cat = exp["category"]
        totals[cat] = totals.get(cat, 0) + exp["amount"]

    print("\n--- Category-wise Summary ---")
    for cat, total in sorted(totals.items(), key=lambda x: x[1], reverse=True):
        print(f"{cat:<15}: {total:>10.2f}")
    print(f"{'Total':<15}: {sum(totals.values()):>10.2f}")


def monthly_summary(expenses):
    if not expenses:
        print("No expenses to summarize.")
        return

    totals = {}
    for exp in expenses:
        month = exp["date"][:7]
        totals[month] = totals.get(month, 0) + exp["amount"]

    print("\n--- Monthly Summary ---")
    for month in sorted(totals.keys()):
        print(f"{month:<10}: {totals[month]:>10.2f}")
    print(f"{'Total':<10}: {sum(totals.values()):>10.2f}")


#  MENU / MAIN

def print_menu():
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Update Expense")
    print("4. Delete Expense")
    print("5. Category-wise Summary")
    print("6. Monthly Summary")
    print("7. Exit")


def main():
    expenses = load_expenses()

    while True:
        print_menu()
        choice = get_valid_menu_choice(["1", "2", "3", "4", "5", "6", "7"])

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            update_expense(expenses)
        elif choice == "4":
            delete_expense(expenses)
        elif choice == "5":
            category_summary(expenses)
        elif choice == "6":
            monthly_summary(expenses)
        elif choice == "7":
            print("Goodbye! Your expenses are saved.")
            break


if __name__ == "__main__":
    main()