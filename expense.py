import csv
import os

FILE = "expenses.csv"

def add_expense():
    date = input("Date (DD-MM-YYYY): ")
    item = input("Item: ")
    amount = input("Amount: ")
    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        if os.stat(FILE).st_size == 0:
            writer.writerow(["Date", "Item", "Amount"])
        writer.writerow([date, item, amount])
    print("Expense Added!")

def view_expenses():
    if not os.path.exists(FILE):
        print("No expenses yet!")
        return
    with open(FILE) as f:
        reader = csv.reader(f)
        for row in reader:
            print(row)

while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")
    choice = input("Choose: ")
    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        break
