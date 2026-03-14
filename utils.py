# utils.py
"""
Shared utility functions for the Financial Tracker application.
"""

# Frequency conversion constants
WEEKS_PER_YEAR = 52
BIWEEK_PERIODS_PER_YEAR = 26
MONTHS_PER_YEAR = 12
DAYS_PER_WEEK = 7
DAYS_PER_BIWEEK = 14
DAYS_PER_MONTH = 30  # Approximate for calculations


def get_yes_no(prompt):
    """
    Prompt user for yes/no input and return normalized response.
    
    Args:
        prompt (str): The question to ask the user
        
    Returns:
        str: 'y' for yes, 'n' for no
    """
    while True:
        response = input(prompt).strip().lower()
        if response in ['y', 'yes']:
            return 'y'
        if response in ['n', 'no']:
            return 'n'
        print("Please enter 'y' for yes or 'n' for no.")


def monthly_from_period(amount, frequency):
    """
    Convert periodic payment amount to monthly equivalent.
    
    Args:
        amount (float): Payment amount per period
        frequency (str): Payment frequency ('weekly', 'biweekly', or 'monthly')
        
    Returns:
        float: Monthly equivalent amount
    """
    if frequency == 'weekly':
        return amount * WEEKS_PER_YEAR / MONTHS_PER_YEAR
    elif frequency == 'biweekly':
        return amount * BIWEEK_PERIODS_PER_YEAR / MONTHS_PER_YEAR
    return amount


def frequency_to_days(frequency):
    """
    Convert frequency string to number of days between payments.
    
    Args:
        frequency (str): Payment frequency ('weekly', 'biweekly', or 'monthly')
        
    Returns:
        int: Number of days between payments
    """
    if frequency == 'weekly':
        return DAYS_PER_WEEK
    elif frequency == 'biweekly':
        return DAYS_PER_BIWEEK
    return DAYS_PER_MONTH


def frequency_from_choice(choice):
    """
    Convert numeric choice to frequency string.
    
    Args:
        choice (str): User input ('1', '2', or '3')
        
    Returns:
        str: Frequency string ('weekly', 'biweekly', or 'monthly')
    """
    return {"1": "weekly", "2": "biweekly", "3": "monthly"}[choice]