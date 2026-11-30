# Wallet Wise - Budgeting and Savings Tracker

# Store the user's financial information
income = 0.0
expenses = []


def display_menu():
    print("\n================================")
    print("       WELCOME TO WALLET WISE")
    print("================================")
    print("1. Enter Income")
    print("2. Track Expenses")
    print("3. View Remaining Balance")
    print("4. Set Savings Goal")
    print("5. Exit")
    print("================================")


def main():
    while True:
        display_menu()

        choice = input("Please select an option (1-5): ")

        if choice == "1":
            print("Income tracking selected.")

        elif choice == "2":
            print("Expense tracking selected.")

        elif choice == "3":
            print("Balance calculator selected.")

        elif choice == "4":
            print("Savings goal selected.")

        elif choice == "5":
            print("Thank you for using Wallet Wise!")
            break

        else:
            print("Invalid selection. Please try again.")


if __name__ == "__main__":
    main()

