expenses = []

def load_expenses():
    with open("expenses.txt", "r") as file:
        expense = file.readline()

def add_expense():
    try:
        name = input("Enter expense: ")
        amount = float(input("Enter expense amount: "))
        expense = {
            "name": name,
            "amount": amount
        }
        expenses.append(expense)
        print("Expense added successfully.")
        return expense
    except ValueError:
        print("Enter a valid amount.")

def view_expenses():
    print("=====ALL EXPENSES=====")
    if len(expenses) == 0:
        print("No expenses recorded yet.")
        return
    
    for index, expense in enumerate(expenses, start=1):
        print(f"{index}. {expense['name']} - KES {expense['amount']:,.2f}")

def total_expenses():
    if len(expenses) == 0:
        print("No expenses recorded yet.")
        return

    total = 0

    for expense in expenses:
        total = total + expense['amount']

    print("=====TOTAL EXPENSES====")
    print(f"Total = KES {total:,.2f}")

def save_expense(expense):
    with open("expenses.txt", "a") as file:
        file.write(f"{expense['name']},{expense['amount']}\n")

new_expense = add_expense()

if new_expense:
    save_expense(new_expense)

view_expenses()

total_expenses()