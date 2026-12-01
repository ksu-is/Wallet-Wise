
# Wallet Wise - Budgeting and Savings Tracker

# Store the user's financial information
income = 0.0
expenses = []
savings_goal = 0.0

def display_menu():
    print("\n================================")
    print("       WELCOME TO WALLET WISE")
    print("================================")
    print("1. Enter Income")
    print("2. Track Expenses")
    print("3. View Remaining Balance")
    print("4. Set Savings Goal")
    print("5. View Expense History")
    print("6. View Spending by Category")
    print("7. Exit")
    print("================================")


def enter_income():
    global income

    try:
        income = float(input("Enter your income: $"))

        if income < 0:
            print("Income cannot be negative.")
            income = 0.0
        else:
            print(f"Income successfully recorded: ${income:.2f}")

    except ValueError:
        print("Please enter a valid number.")


def track_expenses():
    print("\nExpense Categories")
    print("1. Food")
    print("2. Shopping")
    print("3. Bills")
    print("4. Transportation")
    print("5. Entertainment")
    print("6. Other")

    category_choice = input("Select an expense category (1-6): ")

    categories = {
        "1": "Food",
        "2": "Shopping",
        "3": "Bills",
        "4": "Transportation",
        "5": "Entertainment",
        "6": "Other"
    }

    if category_choice not in categories:
        print("Invalid category selection.")
        return

    try:
        amount = float(input("Enter expense amount: $"))

        if amount <= 0:
            print("Expense must be greater than zero.")
            return

        if amount < 0:
            print("Expense cannot be negative.")

        else:
            expenses.append({
                "category": categories[category_choice],
                "amount": amount
    })
            print(f"{categories[category_choice]} expense successfully recorded: ${amount:.2f}")

    except ValueError:
        print("Please enter a valid number.")

def view_expense_history():
    if len(expenses) == 0:
        print("No expenses recorded yet.")
    else:
        print("\n===== EXPENSE HISTORY =====")

        for expense in expenses:
            print(f"Category: {expense['category']}")
            print(f"Amount: ${expense['amount']:.2f}")
            print("---------------------------")

        total = sum(expense["amount"] for expense in expenses)
        print(f"Total Expenses: ${total:.2f}")

def view_category_totals():
    if len(expenses) == 0:
        print("No expenses recorded yet.")
    else:
        category_totals = {}

        for expense in expenses:
            category = expense["category"]
            amount = expense["amount"]

            if category in category_totals:
                category_totals[category] += amount
            else:
                category_totals[category] = amount

        print("\n===== SPENDING BY CATEGORY =====")

        for category, total in category_totals.items():
            print(f"{category}: ${total:.2f}")

        total = sum(expense["amount"] for expense in expenses)

        print("--------------------------------")
        print(f"Total Expenses: ${total:.2f}")

def calculate_balance():
    total_expenses = sum(expense["amount"] for expense in expenses)
    balance = income - total_expenses

    print(f"Total Income: ${income:.2f}")
    print(f"Total Expenses: ${total_expenses:.2f}")
    print(f"Remaining Balance: ${balance:.2f}")

def set_savings_goal():
    global savings_goal

    try:
        savings_goal = float(input("Enter your savings goal: $"))

        if savings_goal <= 0:
            print("Savings goal must be greater than zero.")
            savings_goal = 0.0
        else:
            print(f"Savings goal successfully set: ${savings_goal:.2f}")

    except ValueError:
        print("Please enter a valid number.")

def check_savings_progress():
    if savings_goal <= 0:
        print("Please set a savings goal first.")
    else:
        total_expenses = sum(expense["amount"] for expense in expenses)
        balance = income - total_expenses

        progress = (balance / savings_goal) * 100

        print(f"Savings Goal: ${savings_goal:.2f}")
        print(f"Current Balance: ${balance:.2f}")
        print(f"Savings Progress: {progress:.1f}%")
        if balance >= savings_goal:
            print("Congratulations! You've reached your savings goal!")
        else:
            remaining = savings_goal - balance
            print(f"You're still working toward your savings goal!")
            print(f"You need ${remaining:.2f} more to reach your goal.")

def main():
    while True:
        display_menu()

        choice = input("Please select an option (1-7): ")

        if choice == "1":
            enter_income()

        elif choice == "2":
            track_expenses()

        elif choice == "3":
            calculate_balance()
            check_savings_progress()

        elif choice == "4":
            set_savings_goal()

        elif choice == "5":
            view_expense_history()

        elif choice == "6":
            view_category_totals()

        elif choice == "7":
            print("Thank you for using Wallet Wise!")
            break

        else:
            print("Invalid selection. Please try again.")


if __name__ == "__main__":
    main()