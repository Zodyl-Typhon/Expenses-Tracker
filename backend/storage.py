import json
import os
from datetime import datetime

DATA_FILE = "data/expenses.json"


def load_expenses():
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)

    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w") as f:
            json.dump([], f)

    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_expenses(expenses):
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=4)


def create_expense(amount, category, description):
    # validate amount
    try:
        amount = float(amount)
    except ValueError:
        raise ValueError("Amount must be a number")

    # validate category
    if not category.strip():
        raise ValueError("Category cannot be empty")

    expense = {
        "amount": amount,
        "category": category.strip(),
        "description": description.strip(),
        "date": datetime.now().strftime("%Y-%m-%d")
    }

    return expense