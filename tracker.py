import json
import os
from datetime import datetime

class ExpenseTracker:
    def __init__(self):
        self.expenses=[]
        self.categories=["Food", "Transport", "Entertainment", "Bills", "Shopping", "Other"]
        # self.load_data()
    def add_expense(self):
        print("\n add new expense")
        amount=float(input("amount: "))
        print("categories:")
        for i,category in enumerate(self.categories,1):
            print(f"{i}.{category}")
        while True:
            try:
                cat_choice=int(input("select categores number: "))
                if 1<=cat_choice<=len(self.categories):
                    category=self.categories[cat_choice-1]
                    break
                else:
                    print("invalid choice please try again")
            except ValueError:
                print("please enter integer number")
        description=input("Description(optional): ").strip()
        date=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        expense={
            "amount":amount,
            "category":category,
            "description":description,
            "date":date
        }
        self.expenses.append(expense)
        print("expense added successed!")
        self.save_date()
    def view_expenses(self):
        if not self.expenses:
            print("\n empty record")
            return
        print("\\history\\")
        print("-"*10)
        for i,expense in enumerate(self.expenses,1):
            print(f"{i}.date: {expense['date']}")
            print(f"    amount:{expense['amount']}")
            print(f"    category:{expense['category']}")
            if expense['description']:
                print(f"    description:{expense['description']}")
            print("-"*15)
    def show_summary(self):
        if not self.expenses:
            print("no expenses to summrize")
            return
        total=sum(expense['amount'] for expense in self.expenses)
        print(f"total amount : {total:.2f}")

        print("by category")
        category_totals={}
        for expense in self.expenses:
            category=expense['category']
            category_totals[category] = category_totals.get(category, 0) + expense['amount']
        for category,amount in category_totals.items():
            print(f"{category}---{amount:.2f}")
        
    def save_date(self):
        with open("weeklytask1\\expenses.json" ,"w") as f:
            json.dump(self.expenses,f , indent=2)
            
    def load_data(self):
        if os.path.exists("weeklytask1.expenses.json"):
            with open("weeklytask1\\expenses.json", "r") as f:
                self.expenses=json.load(f)
        # self.load_data=load_data
        self.load_data()
def main():
    tracker=ExpenseTracker()
    
    while True:
        print("\nExpense Tracker Menu:")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Show Summary")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ")
        if choice == "1":
            tracker.add_expense()
        elif choice == "2":
            tracker.view_expenses()
        elif choice == "3":
            tracker.show_summary()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
if __name__ == "__main__":
    main()

#this program help to track your payment history