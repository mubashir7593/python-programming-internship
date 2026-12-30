
# ==========================================
# Personal Expense Tracker
# Python Programming Internship - Day 1
# ==========================================

from datetime import date

# Fixed expense categories
CATEGORIES = ["Food", "Transport", "Bills", "Shopping", "Other"]


# Sample expenses for demonstration
expenses = [
    {"title": "Lunch", "amount": 500.0, "category": "Food", "date": "2026-12-25"},
    {"title": "Bus Fare", "amount": 150.0, "category": "Transport", "date": "2026-12-25"},
    {"title": "Electricity Bill", "amount": 2500.0, "category": "Bills", "date": "2026-12-26"},
    {"title": "Clothes", "amount": 3000.0, "category": "Shopping", "date": "2026-12-27"},
    {"title": "Breakfast", "amount": 350.0, "category": "Food", "date": "2026-12-28"},
    {"title": "Mobile Balance", "amount": 200.0, "category": "Other", "date": "2026-12-29"},
    {"title": "Rickshaw", "amount": 250.0, "category": "Transport", "date": "2026-12-30"}
]


# 1. Add Expense Function
def add_expense():

    print("\n========== ADD EXPENSE ==========")

    # Get expense title
    while True:
        title = input("Enter expense title: ").strip()

        if title:
            break
        else:
            print("Title cannot be empty. Try again.")

    # Get expense amount
    while True:
        try:
            amount = float(input("Enter amount (PKR): "))

            if amount > 0 and amount != float("inf"):
                break
            else:
                print("Amount must be a positive number.")

        except ValueError:
            print("Invalid amount! Please enter a number.")

    # Display fixed categories
    print("\nSelect Category:")

    for number, category in enumerate(CATEGORIES, start=1):
        print(f"{number}. {category}")

    while True:
        choice = input("Enter category number: ").strip()

        if choice.isdigit() and 1 <= int(choice) <= len(CATEGORIES):
            category = CATEGORIES[int(choice) - 1]
            break
        else:
            print("Invalid category! Please select a valid number.")

    # Get today's date
    today = date.today().isoformat()

    # Store expense
    expense = {
        "title": title,
        "amount": amount,
        "category": category,
        "date": today
    }

    expenses.append(expense)

    print("\nExpense added successfully!")


# 2. View All Expenses Function
def view_expenses():

    print("\n================ ALL EXPENSES ================")

    if not expenses:
        print("No expenses found.")
        return

    print("-" * 75)

    print(
        f"{'Title':<22}"
        f"{'Category':<15}"
        f"{'Amount (PKR)':>16}"
        f"{'Date':>18}"
    )

    print("-" * 75)

    total = 0

    for expense in expenses:

        print(
            f"{expense['title']:<22}"
            f"{expense['category']:<15}"
            f"{expense['amount']:>16.2f}"
            f"{expense['date']:>18}"
        )

        total += expense["amount"]

    print("-" * 75)
    print(f"{'Grand Total:':<37} PKR {total:.2f}")
    print("-" * 75)


# 3. View Summary by Category Function
def view_summary():

    print("\n========== CATEGORY SUMMARY ==========")

    if not expenses:
        print("No expenses available for summary.")
        return

    # Calculate total spending
    grand_total = 0

    for expense in expenses:
        grand_total += expense["amount"]

    # Calculate category-wise spending
    category_totals = {}

    for category in CATEGORIES:
        category_totals[category] = 0

    for expense in expenses:
        category = expense["category"]
        category_totals[category] += expense["amount"]

    # Sort categories from highest to lowest
    sorted_categories = sorted(
        category_totals.items(),
        key=lambda item: item[1],
        reverse=True
    )

    print(f"\nTotal Spending: PKR {grand_total:.2f}")
    print("-" * 55)

    print(
        f"{'Category':<18}"
        f"{'Amount (PKR)':>18}"
        f"{'Percentage':>16}"
    )

    print("-" * 55)

    for category, amount in sorted_categories:

        if amount > 0:
            percentage = (amount / grand_total) * 100

            print(
                f"{category:<18}"
                f"{amount:>18.2f}"
                f"{percentage:>15.2f}%"
            )

    print("-" * 55)


# 4. Main Menu Function
def show_menu():

    print("\n===================================")
    print("     PERSONAL EXPENSE TRACKER")
    print("===================================")

    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Summary by Category")
    print("4. Exit")

    print("===================================")


# 5. Main Program
def main():

    print("\nWelcome to Personal Expense Tracker!")

    while True:

        show_menu()

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            view_summary()

        elif choice == "4":
            print("\nThank you for using Expense Tracker!")
            break

        else:
            print("\nInvalid choice! Please select 1-4.")


# Program execution
if __name__ == "__main__":
    main()
