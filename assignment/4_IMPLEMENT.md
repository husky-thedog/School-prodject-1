# SDLC: Deploy Your Project

## Install Instructions

No external libraries are required for this project — it only uses Python's standard library

## Execute the Software

Open a terminal or command prompt.

Run the program with Python:

python main.py

Follow the on-screen prompts to enter your income, expenses, debts, and payoff preferences.

## Use the Software

1. Entering Income Information

You will first be asked to enter your primary income.

A. Choose Your Income Type

The program will ask:

"Do you want to enter your income as hourly or a salary? (H/S)"

Type H if you are paid hourly

Type S if you are paid a salary

B. If You Choose Hourly

You will be prompted to enter:

Hourly rate

Hours worked per week

Pay frequency:

1 = Weekly

2 = Biweekly

3 = Monthly

Take-home pay per period (after taxes)

The program will automatically calculate:

Your monthly gross pay

Your monthly take-home pay

Estimated taxes

Weekly and biweekly equivalents

All of this will be shown in a summary.

C. If You Choose Salary

You will be prompted to enter:

Annual salary

Pay frequency (1, 2, or 3)

Take-home pay per pay period

The program will show the same detailed income summary.

D. Additional Income

The program will then ask:

“Do you have any additional income sources? (y/n)”

If you choose y, you may enter income sources such as:

Side jobs

Tips

Child support

Government benefits

Each additional income source requires:

A name

The amount received

The pay frequency

The software converts every additional income into a monthly value.

2. Entering Monthly Expenses

Next, the program asks:

“Do you have monthly expenses? (y/n)”

If yes, for each expense, you will enter:

Expense name

Monthly amount

Due date (1–31)

Whether it is recurring or not

For insurance, whether it is annual or monthly

The program will:

Convert annual insurance to monthly

Display a summary of all expenses

Calculate your total monthly expenses

3. Entering Debts

The program then asks:

“Do you have debts? (y/n)”

If you select yes, you will enter for each debt:

Debt name

Balance

Minimum payment

Due date

APR (interest rate)

The program will:

Display a debt summary

Calculate total minimum monthly payments

4. Reviewing Your Financial Summary

After income, expenses, and debts are entered, the program calculates:

Total monthly take-home

Total monthly expenses

Total minimum debt payments

Money left after bills

Money left after debts

If your expenses + debts exceed your income, the program will warn you and offer to add more income.

5. Viewing Upcoming Bills

The software will show a list of:

All expenses

All debts

sorted by due date, so you know what is coming up next.

6. Running the Debt Payoff Simulation (Optional)

The program will ask:

“Would you like to run a debt payoff simulation? (y/n)”

If you choose yes:

Enter how many months to simulate

Enter the calendar day of your next pay date

Choose whether to prioritize a specific debt

The simulation will show:

Each pay date

Incoming pay

Expenses due

Minimum debt payments

Extra money applied to a debt (if priority selected)

Updated debt balances over time

This helps you visualize how long it will take to pay off debts.
