import json
import os

FILE = "expenses.json"

# Load expenses
def load_expenses():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

# Save expenses
def save_expenses(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

# Add expense
def add_expense(data):
    name = input("Enter expense name: ")
    amount = float(input("Enter amount: "))
    
    data.append({"name": name, "amount": amount})
    save_expenses(data)
    print("Expense added!")

# View expenses
def view_expenses(data):
    if not data:
        print("No expenses recorded.")
        return
    for i, item in enumerate(data, 1):
        print(f"{i}. {item['name']} - ₹{item['amount']}")

# Total spending
def total_spending(data):
    total = sum(item["amount"] for item in data)
    print(f"Total spending: ₹{total}")

# Main menu
def main():
    data = load_expenses()

    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Spending")
        print("4. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_expense(data)
        elif choice == "2":
            view_expenses(data)
        elif choice == "3":
            total_spending(data)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

main()
