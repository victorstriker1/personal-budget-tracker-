import json
import os

DATA_FILE = "./application_data.json"


def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    return {"income": 0, "savings_goal": 0, "expenses": {}}


def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)


def set_income_and_goal(data):
    data["income"] = float(input("Enter your monthly income: "))
    data["savings_goal"] = float(input("Enter your monthly savings goal: "))
    save_data(data)
    print("✅ Income and savings goal updated.")


def add_expense(data):
    category = input("Enter expense category: ")
    amount = float(input(f"Enter amount for {category}: "))
    data["expenses"][category] = data["expenses"].get(category, 0) + amount
    save_data(data)
    print("✅ Expense added.")


def view_summary(data):
    income = data["income"]
    savings_goal = data["savings_goal"]
    total_expenses = sum(data["expenses"].values())
    remaining_balance = income - total_expenses

    print("\n=== Budget Summary ===")
    print(f"Income: ${income:.2f}")
    print(f"Total Expenses: ${total_expenses:.2f}")
    print(f"Remaining Balance: ${remaining_balance:.2f}")

    if total_expenses > income:
        print("⚠ Warning: Your expenses exceed your income!")

    print("\nExpense Breakdown (% of income):")
    for category, amount in data["expenses"].items():
        percentage = (amount / income) * 100 if income else 0
        print(f"{category}: {percentage:.2f}%")

    print("\nSavings Goal Check:")
    if remaining_balance >= savings_goal:
        print(f"✅ You met your savings goal of ${savings_goal:.2f}!")
    else:
        shortfall = savings_goal - remaining_balance
        print(f"❌ You are short by ${shortfall:.2f} to meet your goal.")


def main():
    data = load_data()

    while True:
        print("\n=== Personal Budget Tracker ===")
        print("1. Set Income & Savings Goal")
        print("2. Add Expense")
        print("3. View Budget Summary")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            set_income_and_goal(data)
        elif choice == "2":
            add_expense(data)
        elif choice == "3":
            view_summary(data)
        elif choice == "4":
            print("💾 Exiting... Data saved.")
            break
        else:
            print("❌ Invalid choice. Try again.")


if __name__ == "__main__":
    main()
