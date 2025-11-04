import os
import json
from datetime import datetime

class FinanceTracker:
    def __init__(self):
        self.expenses = []
        self.categories = ['Food', 'Transportation', 'Housing', 'Utilities', 'Entertainment', 'Others']
        self.data_file = 'expenses.json'
        self.load_expenses()

    def load_expenses(self):
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r') as file:
                try:
                    self.expenses = json.load(file)
                except json.JSONDecodeError:
                    self.expenses = []

    def save_expenses(self):
        with open(self.data_file, 'w') as file:
            json.dump(self.expenses, file, indent=4)

    def add_expense(self):
        amount = float(input("Enter expense amount: "))
        description = input("Enter expense description: ")
        
        print("\nAvailable categories:")
        for i, category in enumerate(self.categories, 1):
            print(f"{i}. {category}")
        
        while True:
            try:
                category_index = int(input("\nSelect category number: ")) - 1
                category = self.categories[category_index]
                break
            except (ValueError, IndexError):
                print("Invalid category. Please try again.")

        date = datetime.now().strftime("%Y-%m-%d")
        
        expense = {
            'date': date,
            'amount': amount,
            'description': description,
            'category': category
        }
        
        self.expenses.append(expense)
        self.save_expenses()
        print("Expense added successfully!")

    def view_expenses(self):
        if not self.expenses:
            print("No expenses recorded yet.")
            return

        for expense in self.expenses:
            print("\n------------------------")
            print(f"Date: {expense['date']}")
            print(f"Amount: ${expense['amount']:.2f}")
            print(f"Description: {expense['description']}")
            print(f"Category: {expense['category']}")

    def generate_monthly_report(self):
        if not self.expenses:
            print("No expenses to generate report.")
            return

        year = int(input("Enter year (YYYY): "))
        month = int(input("Enter month (1-12): "))

        monthly_expenses = []
        total = 0
        category_totals = {category: 0 for category in self.categories}

        for expense in self.expenses:
            date = datetime.strptime(expense['date'], "%Y-%m-%d")
            if date.year == year and date.month == month:
                monthly_expenses.append(expense)
                total += expense['amount']
                category_totals[expense['category']] += expense['amount']

        if not monthly_expenses:
            print(f"No expenses found for {month}/{year}")
            return

        print(f"\nMonthly Report for {month}/{year}")
        print("------------------------")
        print(f"Total Expenses: ${total:.2f}")
        print("\nBreakdown by Category:")
        for category, amount in category_totals.items():
            if amount > 0:
                print(f"{category}: ${amount:.2f}")

def main():
    tracker = FinanceTracker()
    
    while True:
        print("\n=== Personal Finance Tracker ===")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Generate Monthly Report")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ")
        
        if choice == '1':
            tracker.add_expense()
        elif choice == '2':
            tracker.view_expenses()
        elif choice == '3':
            tracker.generate_monthly_report()
        elif choice == '4':
            print("Thank you for using Personal Finance Tracker!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()