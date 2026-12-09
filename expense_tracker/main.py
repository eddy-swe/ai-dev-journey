def load_expenses():
    try:
        with open("expenses.txt", "r") as file:
            loaded_expenses = []

            for line in file:
                name, amount = line.strip().split(",")
                expense = {
                    "name": name,
                    "amount": float(amount)
                }
                loaded_expenses.append(expense)

            return loaded_expenses

    except FileNotFoundError:
        return []

expenses = load_expenses()

def add_expense(): # Collects, creates, and saves a new expense
    try:
        name = input("Enter expense: ")
        if not name.strip():
            print("Expense name cannot be empty")
            return
        amount = float(input("Enter expense amount: "))
        if amount <= 0:
            print("Expense amount must be greater than zero.")
            return
        expense = {
            "name": name,
            "amount": amount
        }
        expenses.append(expense)
        save_expense(expense)
        print("Expense added successfully.")
        return expense
    except ValueError:
        print("Enter a valid amount.")

def view_expenses(): # Displays all recorded expenses
    print("=====ALL EXPENSES=====")
    if len(expenses) == 0:
        print("No expenses recorded yet.")
        return
    
    for index, expense in enumerate(expenses, start=1):
        print(f"{index}. {expense['name']} - KES {expense['amount']:,.2f}")

def total_expenses(): # Calculates total spending.
    if len(expenses) == 0:
        print("No expenses recorded yet.")
        return

    total = 0

    for expense in expenses:
        total = total + expense['amount']

    print("=====TOTAL EXPENSES====")
    print(f"Total = KES {total:,.2f}")

def save_expense(expense): # Writes an expense to the text file.
    with open("expenses.txt", "a") as file:
        file.write(f"{expense['name']},{expense['amount']}\n")

load_expenses()

while True:
    try:
        print("===== EXPENSE TRACKER =====\n")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. View total expenses")
        print("4. Exit")
        choice = int(input("\nEnter your choice: "))
        
        if choice == 1:
            add_expense()
        elif choice == 2:
            view_expenses()
        elif choice == 3:
            total_expenses()
        elif choice == 4:
            print("\nGoodbye. closing...")
            break
        else:
            print("Invalid input. Please select 1-4.")
        
        print()    
    except ValueError:
        print("Enter a number from the menu.")