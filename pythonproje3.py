#terminal expense tracker 
def add_expense(expenses):
    item = input("Enter expense name (e.g., Coffee, Bus ticket): ").strip()
    try:
        amount = float(input("Enter amount (₹): "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
        expenses.append({"item": item, "amount": amount})
        print(f"Added: {item} - ₹{amount:.2f}")
    except ValueError:
        print("Invalid input. Please enter a number for the amount.")

def view_expenses(expenses):
    if not expenses:
        print("\nNo expenses recorded yet.")
        return
    
    print("\n--- Your Expenses ---")
    total = 0
    for idx, entry in enumerate(expenses, start=1):
        print(f"{idx}. {entry['item']}: ₹{entry['amount']:.2f}")
        total += entry["amount"]
    print(f"Total Spent: ₹{total:.2f}")

def main():
    expenses = []
    while True:
        print("\n1. Add Expense | 2. View Summary | 3. Quit")
        choice = input("Choose an option (1-3): ").strip()
        
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1, 2, or 3.")

if __name__ == "__main__":
    main()