"""
Exercise 3: Compound Interest Calculator with Functions
=======================================================

This program uses functions to calculate investment growth.

Concepts covered:
- Defining functions
- Function parameters
- Return values
- Reusing code
"""

# ============================================
# BEGINNER LEVEL - Define a function
# ============================================

# A FUNCTION is a reusable block of code
# You define it once, then use it many times

def compound_interest(principal, rate, years):
    """
    Calculate the final amount with compound interest.

    Parameters:
        principal: starting amount ($)
        rate: annual interest rate (as decimal, e.g., 0.05 means 5%)
        years: number of years

    Returns:
        final_amount: the amount after compound interest
    """
    # The formula: Final Amount = Principal × (1 + Rate)^Years
    final_amount = principal * (1 + rate) ** years
    return final_amount


# Now we can USE the function with different numbers!

print("="*60)
print("COMPOUND INTEREST CALCULATOR")
print("="*60 + "\n")

# Scenario 1: Savings account at 2% for 10 years
initial_money = 1000
savings_rate = 0.02
time_years = 10

savings_result = compound_interest(initial_money, savings_rate, time_years)

print(f"Savings Account:")
print(f"  Starting: ${initial_money:,.2f}")
print(f"  Rate: {savings_rate*100}% per year")
print(f"  Time: {time_years} years")
print(f"  Final: ${savings_result:,.2f}\n")

# Scenario 2: Stock investment at 8% for 10 years
stock_rate = 0.08
stock_result = compound_interest(initial_money, stock_rate, time_years)

print(f"Stock Investment:")
print(f"  Starting: ${initial_money:,.2f}")
print(f"  Rate: {stock_rate*100}% per year")
print(f"  Time: {time_years} years")
print(f"  Final: ${stock_result:,.2f}\n")

# Compare
print(f"Difference: ${stock_result - savings_result:,.2f}")
print(f"Stocks earned {((stock_result - savings_result) / savings_result * 100):.1f}% more!")


# ============================================
# EXERCISE 3A: Compare different rates
# ============================================

print("\n" + "="*60)
print("EXPLORE DIFFERENT INTEREST RATES")
print("="*60 + "\n")

print("Starting with $5,000 for 20 years:\n")

rates = [0.01, 0.02, 0.05, 0.07, 0.10]  # 1%, 2%, 5%, 7%, 10%

for rate in rates:
    result = compound_interest(5000, rate, 20)
    print(f"  {rate*100:3.1f}% return → ${result:10,.2f}")


# ============================================
# EXERCISE 3B: Find break-even time
# ============================================

print("\n" + "="*60)
print("BREAK-EVEN ANALYSIS")
print("="*60)
print("\nHow long until $1,000 doubles?\n")

starting_amount = 1000
target_amount = 2000
growth_rate = 0.07  # 7% annual return

year = 0
current_amount = starting_amount

# Keep looping until we reach the target
while current_amount < target_amount:
    year = year + 1
    current_amount = compound_interest(starting_amount, growth_rate, year)
    print(f"  Year {year:2d}: ${current_amount:10,.2f}")

print(f"\n→ Your money doubles in {year} years at {growth_rate*100}% return!")


# ============================================
# INTERMEDIATE LEVEL - Try different scenarios
# ============================================

print("\n" + "="*60)
print("YOUR TURN: Test different scenarios")
print("="*60 + "\n")

# TODO: Modify the values below and predict the outcome before running

my_principal = 2000
my_rate = 0.03
my_years = 15

print(f"Testing: ${my_principal} at {my_rate*100}% for {my_years} years")
my_result = compound_interest(my_principal, my_rate, my_years)
print(f"Result: ${my_result:,.2f}")


# ============================================
# CHALLENGE: Comparing 3 investment strategies
# ============================================

print("\n" + "="*60)
print("COMPARE 3 INVESTMENT STRATEGIES")
print("="*60 + "\n")

initial = 10000
years_to_invest = 30

# Strategy A: Conservative (bonds, savings)
conservative = compound_interest(initial, 0.03, years_to_invest)

# Strategy B: Moderate (mixed portfolio)
moderate = compound_interest(initial, 0.06, years_to_invest)

# Strategy C: Aggressive (stocks)
aggressive = compound_interest(initial, 0.09, years_to_invest)

print(f"Starting with ${initial:,} over {years_to_invest} years:\n")
print(f"Conservative (3%):  ${conservative:15,.2f}")
print(f"Moderate (6%):      ${moderate:15,.2f}")
print(f"Aggressive (9%):    ${aggressive:15,.2f}")

print(f"\nDifference (Aggressive vs Conservative): ${aggressive - conservative:,.2f}")
print(f"That's {(aggressive / conservative - 1) * 100:.0f}% more money!")

