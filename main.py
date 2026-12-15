import json
import os

FILE_NAME = "expenses.json"

#loading expenses from json file
def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME,"r") as file:
            return json.load(file)
    return []

#saving expenses to json file
def save_expenses(expenses):
    with open(FILE_NAME,"w") as file:
        json.dump(expenses, file, indent=4)

#Adding a new expense
def add_expense(expenses):
    title = input("enter expense name: ")
    category = input("enter category: ").strip()
    try:
        amount = float(input("enter amount: "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("please enter a valid amount.")
        return
    expense = {
        "id": max((item["id"] for item in expenses), default=0) + 1,
        "title": title,
        "category": category,
        "amount": amount
    }
    expenses.append(expense)
    save_expenses(expenses)

    print("Expense added successfully.")

#Viewing all expenses
def view_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return
    print("\n------ALL EXPENSES-------")

    for expense in expenses:
        print(
            "ID:", expense["id"],
            "| Title:", expense["title"],
            "| Category:", expense["category"],
            "| Amount:", expense["amount"],
        )


#Searching expense by category
def search_category(expenses):
    category = input("enter category to search: ").strip().lower()

    found = False
    for expense in expenses:
        if expense["category"].lower() == category:
            print(expense)
            found =True
    if not found:
        print("No expenses found in this category.")


#updating an expense
def update_expense(expenses):
    try:
        expense_id = int(input("enter expense ID to updste: "))
    except ValueError:
        print("enter a valid ID.")
        return
    for expense in expenses:
        if expense["id"] == expense_id:
            print("current expense:",expense)

            new_title=input("enter new title: ")
            new_category=input("enter new category: ")

            try:
                new_amount = float(input("enter new amiunt: "))
                if new_amount <= 0:
                    print("amount must be greater than zero.")
                    return
            except ValueError:
                print("invalid amount")
                return

            expense["title"] = new_title
            expense["category"] = new_category
            expense["amount"] = new_amount

            save_expenses(expenses)
            print("expense updated successfully!")
            return

    print("expense ID not found.")

#deleting an expense
def delete_expense(expenses):
    try:
        expense_id = int(input("enter expense ID to delete: "))
    except ValueError:
        print("enter a valid ID.")
        return
    for expense in expenses:
        if expense["id"] == expense_id:
            expenses.remove(expense)
            save_expenses(expenses)
            print("expense deleted successfully!")
            return
    print("expense ID not found.")

#calculating total expense
def total_expenses(expenses):
    total = 0
    for expense in expenses:
        total = total + expense["amount"]
    print("total expense: ",total)


def main():
    expenses = load_expenses()
    while True:
        print("\n-------EXPENSE TRACKER-------")
        print("1. Add Expense")
        print("2. View Expense")
        print("3. Search Expense")
        print("4. Update Expense")
        print("5. Delete Expense")
        print("6. Total Expense")
        print("7. Exit")

        choice = input("enter your choice: ")
        if choice =="1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            search_category(expenses)
        elif choice == "4":
            update_expense(expenses)
        elif choice == "5":
            delete_expense(expenses)
        elif choice == "6":
            total_expenses(expenses)
        elif choice == "7":
            print("Thanks for using expense Tracker.")
            break
        else:
            print("Invalid choice. please try again.")


if __name__ == "__main__":
    main()
        