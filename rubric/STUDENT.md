# CIT 128 Project: Student Directed Project Student Rubric

**Version:** 5/27/2024

The student provided rubric below is worth **50 points** and is specific to the individual student-directed project description. Students may decide how to divide up the points in consultation with the instructor, who will complete a Pull Request with changes that you must successfully merge into your code. The instructor may choose to modify the rubric or points distribution at any time and will [approve the final rubric](../assignment/APPROVALS.md). Once approved, you may not modify this file without putting in a change request with the instructor.

If no modifications are made to the Student Grading Rubric or the rubric was not approved in the provided section, the instructor will not receive an award from this section. Students may **not** use any element listed in the instructor rubric as part of the student rubric. If you are having trouble knowing where to start, please take a look at the [TIPS.md](../assignment/TIPS.md) file for ideas.


## Student Grading Rubric (50pt)
-----------------------------------------------------------------------------------------------------------------------------
Collects all User Financial Inputs Correctly (7 pts)
  * Program gathers income, expenses, and debt information without errors or data loss.
  * Inputs follow correct formats, and invalid entries are handled.

Correct Monthly Calculations (8 pts)
  * Program correctly computes monthly income, total expenses, total minimum debt payments, and remaining money.
  * Calculations must consistently match expected values.

Debt Payoff Simulation Works (8 pts)
   * The calendar-based payoff simulation runs without crashing.
   * It reduces balances correctly based on available funds, pay frequency, and due dates.
   * Priority debt selection correctly moves that debt to the front of the payment order.
-----------------------------------------------------------------------------------------------------------------------------
Error Handling & Robustness (8 pts)
  * The program handles invalid or unexpected data without crashing.
  * The Edge cases (zero income, no debts, very large numbers) are processed correctly.
  * The program provides informative messages for any errors or unusual situations.

Logical Data Flow Between Modules (7 pts)
   * Income, expenses, and debt data flow correctly from one module to another.
   * Each part of the program receives the correct values and produces the proper output for the next step.
-----------------------------------------------------------------------------------------------------------------------------
Financial Summary Displays Clearly (6 pts)
  * Output includes:
    - Monthly income
    - Total expenses
    - Total minimum debt payments
    - Remaining money
    - Labels are clear, and the formatting is clean.

Payoff Simulation Output Is Understandable (6 pts)
  * Shows payments made, remaining balances, and leftover funds for each pay period.
  * Month-to-month output is easy to read.
