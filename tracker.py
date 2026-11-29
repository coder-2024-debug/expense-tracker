from datetime import date


expenses = []


def show_menu():
    print("\nExpense Tracker")
    print("1. Add an expense")
    print("2. View expenses")
    print("3. View total")
    print("4. Exit")


def add_expense(expenses):
    print("\n--- Add Expense ---")
    description = input("Enter description: ").strip()
    category = input("Enter category: ").strip()

    while True:
        try:
            amount = float(input("Enter amount: $"))
            if amount < 0:
                print("Please enter a positive number.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")

    entry = {
        "date": date.today(),
        "description": description,
        "category": category,
        "amount": amount,
    }
    expenses.append(entry)
    print("Expense added successfully!")


def view_expenses(expenses):
    print("\n--- View Expenses ---")
    if not expenses:
        print("No expenses recorded yet.")
        return

    for index, item in enumerate(expenses, start=1):
        print(
            f"{index}. {item['date']} | {item['category']} | "
            f"{item['description']} - ${item['amount']:.2f}"
        )


def view_total(expenses):
    total = sum(item["amount"] for item in expenses)
    print(f"\nTotal Spent: ${total:.2f}")


def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-4): ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            view_total(expenses)
        elif choice == "4":
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-4.")


if __name__ == "__main__":
    main()
