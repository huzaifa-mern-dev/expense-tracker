import json
from datetime import datetime

FILE_NAME = "expenses.json"

def load_expenses():
    try:
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_expenses(expenses):
    with open(FILE_NAME, "w") as f:
        json.dump(expenses, f, indent=4)

def add_expense(amount, category, description):
    expenses = load_expenses()
    expense = {
        "amount": amount,
        "category": category,
        "description": description,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    expenses.append(expense)
    save_expenses(expenses)
    print("✅ Expense added successfully!")

def show_expenses():
    expenses = load_expenses()
    if not expenses:
        print("⚠️ No expenses found.")
        return
    for e in expenses:
        print(f"{e['date']} | {e['category']} | {e['amount']} | {e['description']}")

def show_summary():
    expenses = load_expenses()
    if not expenses:
        print("⚠️ No expenses to summarize.")
        return
    
    total = sum(e["amount"] for e in expenses)
    print(f"\n💰 Total Spent: {total}")
    
    category_summary = {}
    for e in expenses:
        category_summary[e["category"]] = category_summary.get(e["category"], 0) + e["amount"]
    
    print("\n📊 Category-wise Summary:")
    for category, amount in category_summary.items():
        print(f"{category}: {amount}")

def menu():
    while True:
        print("\n===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. Show All Expenses")
        print("3. Show Summary")
        print("4. Exit")
        
        choice = input("Choose an option: ")
        
        if choice == "1":
            amount = float(input("Enter amount: "))
            category = input("Enter category (Food, Transport, etc.): ")
            description = input("Enter description: ")
            add_expense(amount, category, description)
        
        elif choice == "2":
            show_expenses()
        
        elif choice == "3":
            show_summary()
        
        elif choice == "4":
            print("👋 Exiting Expense Tracker. Goodbye!")
            break
        else:
            print("⚠️ Invalid choice. Try again.")

# Run program
menu()
