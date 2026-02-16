import json
import os
from datetime import datetime
import savefile_manager



def add_expense(target_file, amount, category, date = None):
    expenses = savefile_manager.load_file(target_file)

    if date is None:
        date = datetime.today().strftime("%d/%m/%Y")

    new_expense = {
        "amount": float(amount),
        "category": category.strip(),
        "date": date
    }

    expenses.append(new_expense)
    savefile_manager.save_file(target_file, expenses)

def get_total(target_file):
    expenses = savefile_manager.load_file(target_file)

    total = 0

    for expense in expenses:
        total += float(expense["amount"])

    return total

