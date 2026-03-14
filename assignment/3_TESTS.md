# SLDC: Design Your Tests

## Test Plan

The testing process for the Financial Debt Remover program involves manually verifying each functionality by running the program and following interactive prompts. Testing begins with the income input section, where the user chooses between entering hourly wages or salary. For hourly income, the program is expected to correctly calculate weekly, biweekly, and monthly gross amounts based on the input rate and hours worked. For salary, the program must convert the annual salary into the appropriate monthly, biweekly, and weekly amounts. Once income input is validated, testing proceeds to the monthly expenses section. The user enters multiple expenses with amounts, due dates, and whether they recur monthly. The program should correctly store each expense, display them in a summary, and calculate the total monthly expenses.
---
# SLDC: Design Your Tests

## Test Plan

This test plan describes the manual testing procedures to verify that the Financial Debt Remover program correctly calculates income, expenses, debts, and payment schedules. All tests are performed by running `python main.py` and following interactive prompts with specific test data.

### Testing Environment
**How to Run Tests:**
1. Open terminal/command prompt
2. Navigate to the project directory
3. Execute: `python main.py`
4. Follow the test case instructions below

---

## Manual Test Cases

# Manual Test Cases - Simple Financial Tracker

## Test Case 1: Basic Hourly Income Entry
**Objective:** Verify hourly income calculation works correctly

**Preconditions:** None

**Test Steps:**
1. Run `python main.py`
2. When prompted for income type, enter `H`
3. Enter hourly rate: `20`
4. Enter hours per week: `40`
5. When prompted for pay frequency, enter `2` (biweekly)
6. Enter take-home pay: `1400`
7. For additional income, enter `n`
8. For monthly expenses, enter `n`
9. For debts, enter `n`

**Expected Results:**
- Monthly gross should be approximately $3,466.67
- Biweekly gross should be approximately $1,600
- Tax taken out should be $200 (1600 - 1400)
- Monthly take-home should be approximately $3,033.33
- No errors should occur

---

## Test Case 2: Salary Income with Multiple Additional Sources
**Objective:** Verify salary income and multiple additional income sources

**Test Steps:**
1. Run `python main.py`
2. Enter income type: `S`
3. Enter annual salary: `60000`
4. Enter pay frequency: `3` (monthly)
5. Enter take-home pay: `4000`
6. For additional income, enter `y`
7. Enter income name: `Side Gig`
8. Enter amount: `500`
9. Enter frequency: `3` (monthly)
10. When asked for another income, enter `y`
11. Enter income name: `Freelance`
12. Enter amount: `200`
13. Enter frequency: `1` (weekly)
14. When asked for another income, enter `n`
15. Skip expenses and debts (enter `n`)

**Expected Results:**
- Monthly gross: $5,000
- Primary take-home: $4,000/month
- Side Gig: $500/month
- Freelance: approximately $866.67/month (200 * 52 / 12)
- Total monthly take-home: approximately $5,366.67

---

## Test Case 3: Monthly Expenses with Car Insurance
**Objective:** Test expense entry including special car insurance handling

**Test Steps:**
1. Run through income setup (any valid values)
2. For monthly expenses, enter `y`
3. Enter expense name: `Rent`
4. Enter monthly cost: `1200`
5. Enter due date: `1`
6. Is recurring? `y`
7. Add another expense: `y`
8. Enter expense name: `Car`
9. Is this a car payment, insurance, or other? (payment/insurance/other): `Insurance`
10. Enter monthly cost: `1200`
11. When asked if annual amount: `y` (should divide by 12)
12. Enter due date: `15`
13. Is recurring? `y`
14. Add another expense: `n`
15. Skip debts (enter `n`)

**Expected Results:**
- Rent: $1,200 (due on 1st)
- Car Insurance: $100 (1200/12, due on 15th)
- Total Monthly Expenses: $1,300
- Expenses sorted by due date in upcoming bills

---

## Test Case 4: Multiple Debts Entry
**Objective:** Verify debt information collection and validation

**Test Steps:**
1. Complete income and expense setup
2. For debts, enter `y`
3. Enter debt name: `Credit Card`
4. Enter balance: `5000`
5. Enter minimum payment: `150`
6. Enter due date: `20`
7. Enter APR: `18.99`
8. Add another debt: `y`
9. Enter debt name: `Student Loan`
10. Enter balance: `25000`
11. Enter minimum payment: `300`
12. Enter due date: `5`
13. Enter APR: `6.5`
14. Add another debt: `n`

**Expected Results:**
- Credit Card shows balance $5,000, min payment $150
- Student Loan shows balance $25,000, min payment $300
- Total minimum payments: $450
- Debts appear in upcoming bills list

---

## Test Case 5: Invalid Input Validation
**Objective:** Test error handling for invalid inputs

**Test Steps:**
1. Run `python main.py`
2. For income type, enter `X` (invalid) - should re-prompt
3. Then enter `H`
4. For hourly rate, enter `abc` (invalid) - should re-prompt
5. Then enter `-5` (negative) - should show error
6. Then enter `15000` (too high) - should show error
7. Then enter `25` (valid)
8. For hours per week, enter `200` (>168) - should show error
9. Then enter `40` (valid)
10. Continue with valid inputs

**Expected Results:**
- Each invalid input shows appropriate error message
- Program re-prompts without crashing
- Valid inputs are eventually accepted

---

## Test Case 6: Negative Balance Warning
**Objective:** Verify behavior when expenses exceed income

**Test Steps:**
1. Run `python main.py.`
2. Enter hourly income: `10`, hours: `20`, biweekly pay
3. Take-home: `300` (biweekly = ~$650/month)
4. Additional income: `.n`
5. Enter expenses: Rent $1000, due date 1
6. Add no more expenses
7. Enter debts: Credit Card, balance $2000, min payment $50, due 15, APR 15
8. Add no more debts

**Expected Results:**
- Warning message: "Your expenses and debt payments exceed your income!"
- Prompted to add another income source
- Shows a negative amount for "Money Left After Debt."

---

## Test Case 7: Debt Payoff Simulation with Priority
**Objective:** Test the debt payoff simulation feature

**Test Steps:**
1. Complete setup with:
   - Take-home: $2000 biweekly
   - Expenses: $800/month total
   - Two debts: Card A ($3000, $100 min), Card B ($2000, $75 min)
2. When asked to runa  simulation, enteryy`
3. Enter months to simulate: `6`
4. Enter next pay date: `1`
5. Prioritize debt: `y`
6. Select debt 1 (Card A)

**Expected Results:**
- Simulation runs for 6 months
- Shows payment schedule for each period
- Pays minimums on both debts first
- Extra payments go to Card A (priority debt)
- Shows declining balances
- Shows final balances after 6 months

---

## Test Case 8: Expense Due Date Edge Cases
**Objective:** Test handling of due dates at month boundaries

**Test Steps:**
1. Complete income setup
2. Add expenses:
   - Expense 1: due date `31`
   - Expense 2: due date `1`
   - Expense 3: due date `15`
3. Add debts:
   - Debt 1: due date `30`
   - Debt 2: due date `2`

**Expected Results:**
- All due dates accepted (1-31 range)
- Upcoming bills sorted correctly: 1st, 2nd, 15th, 30th, 31st
- No errors for dates like 31st (even in months without 31 days)

---

---

## Test Case 10: Complete End-to-End Scenario
**Objective:** Full application workflow test

**Test Steps:**
1. Run `python main.py`
2. **Income:** Salary $75,000, monthly pay, take-home $4,500
3. **Additional Income:** Side job $600/month
4. **Expenses:**
   - Rent: $1,500, due 1st, recurring
   - Utilities: $150, due 5th, recurring
   - Car Payment: $400, due 10th, recurring
5. **Debts:**
   - Credit Card: $8,000 balance, $200 min, due 20th, 19.99% APR
   - Personal Loan: $5,000 balance, $150 min, due 25th, 8.5% APR
6. **Simulation:**
   - Run simulation: `y`
   - 12 months
   - Next pay date: 1
   - Prioritize Credit Card: `y`, select 1

**Expected Results:**
- Total monthly take-home: $5,100
- Total expenses: $2,050
- Total debt minimums: $350
- Money left after debt: $2,700
- Simulation shows 12 months of payments
- Credit Card receives extra payments
- Both balances decrease over time
- Running balance tracked correctly
- No errors throughout entire flow

---
## Video Demonstration of Your Testing

Replace this line with a Clickable Link to the video demonstration of your testing here using a markdown link format. Use your test plan to help demonstrate your program.

test casing 1-3 Video:
https://drive.google.com/file/d/1iwdV7w14S-UkiVeYEcDYC65hk-2IXrVD/view?usp=sharing
