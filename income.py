# income.py

class IncomeError(Exception):
    pass

class InvalidIncomeValueError(IncomeError):
    pass

def ask_yes_no(prompt):
    while True:
        r = input(prompt).strip().lower()
        if r in ['y','yes']:
            return 'y'
        if r in ['n','no']:
            return 'n'
        print("Please enter 'y' for yes or 'n' for no.")

def _freq_from_choice(choice):
    return {"1": "weekly", "2": "biweekly", "3": "monthly"}[choice]

def _monthly_from_period(amount, freq):
    if freq == 'weekly':
        return amount * 52.0 / 12.0
    if freq == 'biweekly':
        return amount * 26.0 / 12.0
    return amount

def get_income():
    print("\n--- INCOME INFORMATION ---")

    while True:
        t = input("Do you want to enter your income as hourly or salary? (H/S): ").strip().lower()
        if t in ['h','s']:
            break
        print("Please enter H or S.")

    if t == 'h':
        while True:
            try:
                hourly = float(input("Enter your hourly rate: $"))
                if hourly <= 0:
                    raise InvalidIncomeValueError("Hourly rate must be > 0")
                if hourly > 10000:
                    raise InvalidIncomeValueError("Hourly rate seems unreasonably high")
                break
            except ValueError:
                print("Please enter a valid number.")
            except InvalidIncomeValueError as e:
                print(e)

        while True:
            try:
                hours = float(input("How many hours do you work per week? "))
                if hours <= 0:
                    raise InvalidIncomeValueError("Hours must be > 0")
                if hours > 168:
                    raise InvalidIncomeValueError("Hours cannot exceed 168/week")
                break
            except ValueError:
                print("Please enter a valid number.")
            except InvalidIncomeValueError as e:
                print(e)

        weekly_gross = hourly * hours
        monthly_gross = weekly_gross * 52.0 / 12.0
    else:
        while True:
            try:
                annual = float(input("Enter your annual salary: $"))
                if annual <= 0:
                    raise InvalidIncomeValueError("Salary must be > 0")
                if annual > 1e9:
                    raise InvalidIncomeValueError("Salary seems unreasonably high")
                break
            except ValueError:
                print("Please enter a valid number.")
            except InvalidIncomeValueError as e:
                print(e)
        monthly_gross = annual / 12.0

    while True:
        print("\nWhen do you get paid?")
        print("1 = Weekly, 2 = Biweekly, 3 = Monthly")
        fc = input("Enter 1, 2, or 3: ").strip()
        if fc in ['1','2','3']:
            break
        print("Please enter 1, 2, or 3.")
    frequency = _freq_from_choice(fc)

    while True:
        try:
            take_home = float(input(f"Enter your take-home pay per {frequency} period: $"))
            if take_home <= 0:
                raise InvalidIncomeValueError("Take-home must be > 0")
            break
        except ValueError:
            print("Please enter a valid number.")
        except InvalidIncomeValueError as e:
            print(e)

    if frequency == 'weekly':
        gross_period = monthly_gross * 12.0 / 52.0
    elif frequency == 'biweekly':
        gross_period = (monthly_gross * 12.0 / 52.0) * 2
    else:
        gross_period = monthly_gross

    tax_taken_out = round(gross_period - take_home,2)
    monthly_take_home = round(_monthly_from_period(take_home, frequency),2)

    return {
        "monthly_gross": round(monthly_gross,2),
        "monthly_take_home": monthly_take_home,
        "take_home": round(take_home,2),
        "frequency": frequency,
        "tax_taken_out": tax_taken_out
    }

def get_additional_incomes():
    extras = []
    while True:
        ans = ask_yes_no("Do you have other income sources (side job, benefits, etc.)? (y/n): ")
        if ans == 'n':
            break
        name = input("Enter a name/label for this income (e.g., 'Side gig'): ").strip() or "Other"
        while True:
            try:
                amt = float(input(f"Enter the take-home amount for '{name}': $"))
                if amt <= 0:
                    print("Amount must be > 0")
                    continue
                break
            except ValueError:
                print("Please enter a valid number.")
        while True:
            print("When is this income paid?")
            print("1 = Weekly, 2 = Biweekly, 3 = Monthly")
            fc = input("Enter 1, 2, or 3: ").strip()
            if fc in ['1','2','3']:
                freq = _freq_from_choice(fc)
                break
            print("Please enter 1,2 or 3.")
        monthly_equiv = round(_monthly_from_period(amt,freq),2)
        extras.append({
            "name": name,
            "amount": round(amt,2),
            "frequency": freq,
            "monthly_equiv": monthly_equiv
        })
    return extras
