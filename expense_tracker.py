import csv
import os
from datetime import datetime

filename = "expenses.csv"

if not os.path.exists(filename):
    with open(filename, mode='w', newline='') as file:
        writer = csv.writer(file)
        # Header row
        writer.writerow(["Date", "Amount", "Category", "Description"])

def add_expense():
    date = input("Enter date (YYYY-MM-DD) or leave blank for today: ")
    if date == "":
        date = datetime.today().strftime("%Y-%m-%d")
    
    amount = float(input("Enter amount: "))
    category = input("Enter category (Food, Travel, etc.): ")
    description = input("Enter description (optional): ")
    
    with open(filename, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([date, amount, category, description])
    
    print("Expense added successfully!\n")

def view_expenses():
    print("\nAll Expenses:")
    with open(filename, mode='r') as file:
        reader = csv.reader(file)
        next(reader)  # Skip header
        for row in reader:
            print(f"Date: {row[0]}, Amount: {row[1]}, Category: {row[2]}, Description: {row[3]}")
    print()

def total_spending():
    total = 0
    with open(filename, mode='r') as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            total += float(row[1])
    print(f"\nTotal Spending: {total}\n")

def category_summary():
    summary = {}
    with open(filename, mode='r') as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            category = row[2]
            amount = float(row[1])
            if category in summary:
                summary[category] += amount
            else:
                summary[category] = amount
                
    print("\nCategory-wise Spending:")
    for cat, amt in summary.items():
        print(f"{cat}: {amt}")
    print()

def main():
    while True:
        print("=== Expense Tracker ===")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Total Spending")
        print("4. Category-wise Summary")
        print("5. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_spending()
        elif choice == "4":
            category_summary()
        elif choice == "5":
            print("Exiting... Bye!")
            break
        else:
            print("Invalid choice! Try again.\n")

if __name__ == "__main__":
    main()
