# expenses.py

class ExpenseError(Exception):
    pass

class InvalidExpenseValueError(ExpenseError):
    pass

def get_yes_no(prompt):
    while True:
        r = input(prompt).strip().lower()
        if r in ['y','yes']:
            return 'y'
        if r in ['n','no']:
            return 'n'
        print("Please enter 'y' for yes or 'n' for no.")

def get_expenses():
    print("\n--- Monthly Expenses ---")
    expenses = []
    has = get_yes_no("Do you have monthly expenses? (y/n): ")
    if has == 'n':
        return expenses

    while True:
        name = input("\nEnter the name of the expense (e.g., 'Rent'): ").strip() or "Unnamed"

        # Car special handling
        special_car = False
        car_type = None
        ln = name.lower()
        if 'car' in ln or 'auto' in ln or 'vehicle' in ln:
            special_car = True
            while True:
                c = input("Is this a car payment, insurance, or other? (payment/insurance/other): ").strip().lower()
                if c in ['payment','insurance','other']:
                    car_type = c
                    break
                print("Please enter 'payment', 'insurance', or 'other'.")

        while True:
            try:
                amt = float(input("Enter the monthly cost: $"))
                if amt <= 0:
                    raise InvalidExpenseValueError("Expense must be greater than zero")
                break
            except ValueError:
                print("Please enter a valid number.")
            except InvalidExpenseValueError as e:
                print(e)

        # Insurance annual handling
        if special_car and car_type == 'insurance':
            ans = get_yes_no("Is this insurance an annual amount (y) or monthly (n)? (y/n): ")
            if ans == 'y':
                amt = round(amt / 12.0, 2)

        while True:
            try:
                dd = int(input("Enter the due date (1-31): "))
                if 1 <= dd <= 31:
                    break
                print("Due date must be 1-31.")
            except ValueError:
                print("Please enter a valid number.")

        recurring = (get_yes_no("Is this a recurring monthly expense? (y/n): ") == 'y')

        expenses.append({
            "name": name,
            "amount": round(amt, 2),
            "due_date": dd,
            "recurring": recurring
        })

        another = get_yes_no("\nAdd another expense? (y/n): ")
        if another == 'n':
            break
    return expenses

def calculate_total_expenses(expenses):
    return round(sum(e["amount"] for e in expenses), 2)

def display_expenses_summary(expenses):
    if not expenses:
        print("\nYou have no monthly expenses.")
        return
    print("\n--- Expense Summary ---")
    for e in expenses:
        rec = "Recurring" if e.get("recurring", True) else "One-time"
        print(f"{e['name']} (Due: {e['due_date']}, {rec}): ${e['amount']:.2f}")
    print(f"\nTotal Monthly Expenses: ${calculate_total_expenses(expenses):.2f}")
