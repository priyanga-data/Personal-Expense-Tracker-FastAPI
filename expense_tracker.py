import json
expenses=[]

def save_expenses():
    with open("expenses.json","w")as file:
        json.dump(expenses,file,indent=4)
    print("Expenses saved Successfully!")

def load_expenses():
    global expenses
    try:
        with open("expenses.json","r") as file:
            expenses = json.load(file)
    except FileNotFoundError:
        expenses = []
    print("previous expenses loaded succcessfully")


def add_expense():
    category = input("enter expense category:")
    try:

        amount = float(input("enter category amount:"))
        if amount<=0:
            print("Amoumt must be greater than 0!") 
            return
    except ValueError:
        print("please enter a valid number")
        return

    expense={
        "category":category,
        "amount":amount
    }

    expenses.append(expense)
    print("Expense added successfully")

load_expenses()

while True:
    add_expense()
    choice = input("Do You Want To Add Another Expense?(yes/no):") 

    if choice.lower()=="no":
        break
save_expenses()


print("\nYour Expenses:")
print(expenses)

def calculate_total():
    total=0
    for expense in expenses:
        total = total+expense["amount"]
    print("Total Amount Spent:",total)



def highest_expense():
    if not expenses:
        print("No expenses available")
        return
    highest=expenses[0]

    for expense in expenses:
        if expense["amount"] > highest["amount"]:
            highest = expense
    print("Highest Expense Category:", highest["category"])
    print("Highest Expenses Amount:",highest["amount"])

def view_by_category():
    search_category = input("Enter Category to search:")
    category_total = 0
    print("\nExpenses is",search_category,":")

    for expense in expenses:
        if expense["category"].lower() == search_category.lower():
            print(expense["category"], " -", expense["amount"]) 
            category_total += expense["amount"]
    if category_total==0:
        print("No expenses found in this category")

    else:
        print("Total category expense:",category_total)


def menu():

    while True:

        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Calculate Total")
        print("4. Find Highest Expense")
        print("5. View Expenses by Category")
        print("6. Delete expenses")
        print("7. count expense")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()
            save_expenses()

        elif choice == "2":
            display_expenses()

        elif choice == "3":
            calculate_total()

        elif choice == "4":
            highest_expense()

        elif choice == "5":
            view_by_category()

        elif choice =="6":
            delete_expense()

        elif choice=="7":
            count_expense()

        elif choice == "8":
            print("Thank you for using Personal Expense Tracker!")
            break

        else:
            print("Invalid choice! Please try again.")


def display_expenses():
    print("\n-------ALL EXPENSES-------")
    if not expenses:
        print("no expenses available")
        return
    for index,expense in enumerate(expenses,start=1):
        print(
            index,
            ".",
            expense["category"],
            "-Rs.",
            expense["amount"]
        )

def count_expense():
    total_expenses = len(expenses)
    print("total Number of Expenses:",total_expenses) 

def delete_expense():
    display_expenses()
    if not expenses:
        return
    try:
        choice = int(input("Enter expense number to delete:"))
        if 1 <= choice <= len(expenses):
            deleted = expenses.pop(choice-1)
            save_expenses()
            print("Expense deleted successfully")
            print("Deleted:",deleted["category"] , "-",deleted["amount"])

        else:
            print("invalid expense number!")
    except ValueError:
        print("please enter a valid number")
    

load_expenses()
menu()
