# debt.py

class DebtError(Exception):
    pass

class InvalidDebtValueError(DebtError):
    pass

def get_yes_no(prompt):
    while True:
        r = input(prompt).strip().lower()
        if r in ['y','yes']:
            return 'y'
        if r in ['n','no']:
            return 'n'
        print("Please enter 'y' for yes or 'n' for no.")

def get_all_debts():
    print("\n--- Debt Information ---")
    debts = []
    has = get_yes_no("Do you have debts? (y/n): ")
    if has == 'n':
        return debts

    while True:
        name = input("\nEnter the name of the debt (e.g., 'Credit Card'): ").strip() or "Unnamed Debt"

        while True:
            try:
                bal = float(input("Enter the current balance: $"))
                if bal <= 0:
                    raise InvalidDebtValueError("Debt balance must be > 0")
                break
            except ValueError:
                print("Please enter a valid number.")
            except InvalidDebtValueError as e:
                print(e)

        while True:
            try:
                min_pay = float(input("Enter the minimum monthly payment: $"))
                if min_pay <= 0:
                    raise InvalidDebtValueError("Minimum payment must be > 0")
                break
            except ValueError:
                print("Please enter a valid number.")
            except InvalidDebtValueError as e:
                print(e)

        while True:
            try:
                dd = int(input("Enter the due date of this debt (1-31): "))
                if 1 <= dd <= 31:
                    break
                print("Due date must be 1-31.")
            except ValueError:
                print("Please enter a valid number.")

        while True:
            try:
                apr = float(input("Enter the APR for this debt (in %): "))
                if apr < 0:
                    raise InvalidDebtValueError("APR cannot be negative")
                break
            except ValueError:
                print("Please enter a valid number.")
            except InvalidDebtValueError as e:
                print(e)

        debts.append({
            "name": name,
            "balance": round(bal, 2),
            "minimum_payment": round(min_pay, 2),
            "due_date": dd,
            "apr": apr
        })

        another = get_yes_no("\nAdd another debt? (y/n): ")
        if another == 'n':
            break

    return debts

def calculate_total_minimum_payments(debts):
    return round(sum(d["minimum_payment"] for d in debts), 2)

def display_debt_summary(debts):
    if not debts:
        print("\nYou have no debts.")
        return
    print("\n--- Debt Summary ---")
    for d in debts:
        print(f"{d['name']} (Due: {d['due_date']}, APR: {d['apr']}%): ${d['minimum_payment']:.2f}")
    print(f"\nTotal Minimum Debt Payments: ${calculate_total_minimum_payments(debts):.2f}")
