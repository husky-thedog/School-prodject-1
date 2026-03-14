#!/usr/bin/env python3
from datetime import datetime
import traceback

from income import get_income, get_additional_incomes
from expenses import get_expenses, calculate_total_expenses, display_expenses_summary
from debt import get_all_debts, calculate_total_minimum_payments, display_debt_summary
from payoff import pay_off_debts_with_calendar
from utils import get_yes_no, WEEKS_PER_YEAR, MONTHS_PER_YEAR


def main():
    """Main application function."""
    try:
        _print_header()
        
        # STEP 1: Collect Income Information
        primary = get_income()
        additional = get_additional_incomes()
        
        monthly_gross_primary = primary["monthly_gross"]
        take_home_primary = primary["take_home"]
        primary_freq = primary["frequency"]
        tax_taken_out = primary["tax_taken_out"]
        monthly_take_home_primary = primary["monthly_take_home"]

        _display_income_summary(primary, additional, monthly_take_home_primary, 
                                take_home_primary, primary_freq)
        _display_income_breakdown(monthly_gross_primary, primary_freq, 
                                tax_taken_out, take_home_primary)

        # STEP 2: Collect Monthly Expenses
        print("\nSTEP 2: MONTHLY EXPENSES")
        try:
            expenses = get_expenses()
            display_expenses_summary(expenses)
            total_expenses = calculate_total_expenses(expenses)
        except Exception as e:
            print(f"Expense error: {e}")
            expenses = []
            total_expenses = 0.0

        # STEP 3: Collect Debt Information
        print("\nSTEP 3: DEBT INFORMATION")
        try:
            debts = get_all_debts()
            display_debt_summary(debts)
            total_min_payments = calculate_total_minimum_payments(debts)
        except Exception as e:
            print(f"Debt error: {e}")
            debts = []
            total_min_payments = 0.0

        # Calculate financial summary
        total_monthly_take_home = monthly_take_home_primary + sum(
            inc['monthly_equiv'] for inc in additional
        )
        net_after_expenses = round(total_monthly_take_home - total_expenses, 2)
        net_after_debt = round(net_after_expenses - total_min_payments, 2)

        # Display financial summary
        _display_financial_summary(total_monthly_take_home, total_expenses, 
                                     total_min_payments, net_after_expenses, net_after_debt)

        # Handle negative balance scenario
        if net_after_debt < 0:
            additional = _handle_negative_balance(additional, total_monthly_take_home,
                                                    total_expenses, total_min_payments)
            # Recalculate with new income
            total_monthly_take_home = monthly_take_home_primary + sum(
                inc['monthly_equiv'] for inc in additional
            )
            net_after_expenses = round(total_monthly_take_home - total_expenses, 2)
            net_after_debt = round(net_after_expenses - total_min_payments, 2)
            print(f"\nUpdated Monthly Take-home: ${total_monthly_take_home:.2f}")
            print(f"Updated Money Left After Debt: ${net_after_debt:.2f}")

        # Display upcoming bills sorted by due date
        _display_upcoming_bills(expenses, debts)

        # Run debt payoff simulation if desired
        if debts or expenses:
            _run_payoff_simulation(debts, expenses, take_home_primary, primary_freq)

        print("\nThank you for using the Simple Financial Tracker!")

    except KeyboardInterrupt:
        print("\nProgram interrupted by user.")
    except Exception as e:
        print(f"Critical error: {e}")
        traceback.print_exc()


def _print_header():
    """Print application header."""
    print("=" * 50)
    print("        SIMPLE FINANCIAL TRACKER")
    print("=" * 50)


def _display_income_summary(primary, additional, monthly_take_home_primary, 
                             take_home_primary, primary_freq):
    """Display summary of all income sources."""
    print("\n--- Income ---")
    print(f"Work: ${monthly_take_home_primary:.2f} /mo "
          f"(take-home {take_home_primary:.2f} per {primary_freq})")
    
    if additional:
        for inc in additional:
            print(f"{inc['name']}: ${inc['monthly_equiv']:.2f} /mo "
                  f"(take-home {inc['amount']:.2f} per {inc['frequency']})")


def _display_income_breakdown(monthly_gross_primary, primary_freq, 
                               tax_taken_out, take_home_primary):
    """Display detailed income breakdown."""
    weekly_gross = round(monthly_gross_primary * MONTHS_PER_YEAR / WEEKS_PER_YEAR, 2)
    biweekly_gross = round(weekly_gross * 2.0, 2)

    print("\n--- Income Breakdown ---")
    print(f"Monthly Gross:      ${monthly_gross_primary:.2f}")
    print(f"Biweekly Gross:     ${biweekly_gross:.2f}")
    print(f"Weekly Gross:       ${weekly_gross:.2f}")
    print(f"Tax taken out based on {primary_freq} period: ${tax_taken_out:.2f}")
    print(f"Your take-home pay per {primary_freq} period is: ${take_home_primary:.2f}")


def _display_financial_summary(total_monthly_take_home, total_expenses, 
                                 total_min_payments, net_after_expenses, net_after_debt):
    """Display comprehensive financial summary."""
    print("\n" + "=" * 50)
    print("            FINANCIAL SUMMARY")
    print("=" * 50)
    print(f"Total Monthly Take-home: ${total_monthly_take_home:.2f}")
    print(f"Monthly Expenses:       -${total_expenses:.2f}")
    print(f"Minimum Debt Payments:  -${total_min_payments:.2f}")
    print("-" * 50)
    print(f"Money Left After Bills: ${net_after_expenses:.2f}")
    print(f"Money Left After Debt:  ${net_after_debt:.2f}")


def _handle_negative_balance(additional, total_monthly_take_home, 
                              total_expenses, total_min_payments):
    """
    Handle scenario where expenses exceed income.
    
    Returns:
        list: Updated additional income list
    """
    print("\nWARNING: Your expenses and debt payments exceed your income!")
    add_more = get_yes_no("Would you like to add another income source? (y/n): ")
    
    if add_more == 'y':
        new_incomes = get_additional_incomes()
        additional.extend(new_incomes)
    
    return additional


def _display_upcoming_bills(expenses, debts):
    """Display all bills and debts sorted by due date."""
    print("\n--- Upcoming Bills and Debts by Due Date ---")
    all_items = []
    
    for expense in expenses:
        all_items.append({
            "name": expense["name"],
            "amount": expense["amount"],
            "due_date": expense["due_date"],
            "type": "Expense"
        })
    
    for debt in debts:
        all_items.append({
            "name": debt["name"],
            "amount": debt["minimum_payment"],
            "due_date": debt["due_date"],
            "type": "Debt"
        })
    
    all_items.sort(key=lambda x: x["due_date"])
    
    if not all_items:
        print("No bills or debts to display.")
    else:
        for item in all_items:
            print(f"{item['type']}: {item['name']} | "
                  f"Amount: ${item['amount']:.2f} | Due: {item['due_date']}")


def _run_payoff_simulation(debts, expenses, take_home_primary, primary_freq):
    """Run interactive debt payoff simulation."""
    simulate = get_yes_no("\nWould you like to run a debt payoff simulation? (y/n): ")
    
    if simulate == 'y':
        months = int(input("Enter how many months to simulate: "))
        next_day = int(input("Enter the day of your next pay date (1-31): "))
        next_pay = datetime(datetime.now().year, datetime.now().month, next_day)
        
        priority_name = None
        if debts:
            prioritize = get_yes_no("Do you want to prioritize a debt? (y/n): ")
            if prioritize == 'y' and len(debts) > 1:
                for idx, debt in enumerate(debts, 1):
                    print(f"{idx}. {debt['name']} - Balance: ${debt['balance']:.2f}")
                while True:
                    choice = int(input("Enter the number of debt to prioritize: "))
                    if 1 <= choice <= len(debts):
                        priority_name = debts[choice - 1]['name']
                        break
        
        pay_off_debts_with_calendar(debts, expenses, take_home_primary, 
                                    primary_freq, months, next_pay, priority_name)


if __name__ == '__main__':
    main()