import json

# ---------- Persistence ----------
def load_expenses():
    try:
        with open("expenses.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {
            "food": 0,
            "travel": 0,
            "shopping": 0
        }

def save_expenses(expenses):
    with open("expenses.json", "w") as file:
        json.dump(expenses, file, indent=2)

# ---------- Business Logic ----------
def add_expense(expenses, category, amount):
    expenses[category] += amount

def print_summary(expenses):
    total_spend = sum(expenses.values())
    max_category = max(expenses, key=expenses.get)

    print("\n----- Summary Report -----")
    print("Total spend:", total_spend)
    print("Highest category:", max_category, "-", expenses[max_category])

# ---------- Main Program ----------
def main():
    expenses = load_expenses()
    print("Current expenses:", expenses)

    category = input("Enter category (food/travel/shopping): ").strip().lower()

    try:
        amount = int(input("Enter amount: "))
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    if category in expenses:
        add_expense(expenses, category, amount)
        print("Expense added successfully.")
    else:
        print("Invalid category.")

    print("Updated expenses:", expenses)
    print_summary(expenses)
    save_expenses(expenses)

if __name__ == "__main__":
    main()
