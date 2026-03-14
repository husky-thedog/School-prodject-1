# payoff.py

from datetime import datetime, timedelta
import calendar

class PayoffError(Exception):
    pass

def pay_off_debts_with_calendar(debts, expenses, take_home, frequency, months_to_simulate, next_pay_date, priority_debt=None):
    if months_to_simulate <= 0:
        raise PayoffError("Months to simulate must be positive")
    if not debts and not expenses:
        raise PayoffError("Nothing to simulate")

    if frequency == 'weekly':
        period_days = 7
    elif frequency == 'biweekly':
        period_days = 14
    else:
        period_days = 30

    balances = {d['name']: d['balance'] for d in debts}
    if not priority_debt and debts:
        priority_debt = debts[0]['name']

    current_date = next_pay_date
    running_balance = 0.0

    print("\n--- Payment Simulation Calendar ---")
    for month in range(1, months_to_simulate + 1):
        print(f"\nMonth {month} (Pay Date: {current_date.strftime('%Y-%m-%d')})")
        available = round(take_home + running_balance, 2)
        print(f"Your take-home pay per period is: ${take_home:.2f}")
        if running_balance != 0:
            print(f"Carryover from previous period: ${running_balance:.2f}")
            print(f"Total available this period: ${available:.2f}")

        # pay expenses due <= current day
        for e in expenses:
            if e.get('recurring', True) and e['due_date'] <= current_date.day:
                print(f"Paid expense: {e['name']} (${e['amount']:.2f})")
                available = round(available - e['amount'], 2)

        # pay minimum debt payments
        sorted_debts = sorted(debts, key=lambda d: d['name'] != priority_debt)
        for d in sorted_debts:
            name = d['name']
            if balances.get(name,0) <= 0:
                continue
            if d['due_date'] <= current_date.day:
                min_due = min(d['minimum_payment'], balances[name])
                pay_amt = min(min_due, max(0.0, available))
                if pay_amt > 0:
                    balances[name] = round(balances[name] - pay_amt, 2)
                    available = round(available - pay_amt, 2)
                    print(f"Paid ${pay_amt:.2f} (minimum) toward {name} (Remaining: ${balances[name]:.2f})")

        # extra toward priority debt
        if available > 0 and priority_debt in balances and balances[priority_debt] > 0:
            extra = min(balances[priority_debt], available)
            balances[priority_debt] = round(balances[priority_debt] - extra, 2)
            available = round(available - extra, 2)
            print(f"Paid extra ${extra:.2f} toward priority debt {priority_debt} (Remaining: ${balances[priority_debt]:.2f})")

        running_balance = round(available, 2)
        print(f"Funds left after payments: ${running_balance:.2f}")

        # advance date
        if frequency == 'monthly':
            year = current_date.year + (current_date.month // 12)
            month = current_date.month + 1
            if month == 13:
                month = 1
                year += 1
            day = min(current_date.day, calendar.monthrange(year, month)[1])
            current_date = current_date.replace(year=year, month=month, day=day)
        else:
            current_date = current_date + timedelta(days=period_days)

    print("\n--- Final Debt Balances ---")
    for name, bal in balances.items():
        print(f"{name} : ${bal:.2f}")
    return balances
