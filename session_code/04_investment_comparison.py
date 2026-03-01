"""
Exercise 4: Investment Comparison Tool - Main Project
======================================================

This is the capstone project for the session.
We'll build a tool that compares two investment strategies over time.

Concepts used:
- Functions
- Lists
- Loops
- Conditional statements (if/else)
"""

# ============================================
# PART 1: Define the simulation function
# ============================================

def investment_simulation(initial_amount, annual_return, years):
    """
    Simulate investment growth year by year.

    Parameters:
        initial_amount: starting money ($)
        annual_return: annual return rate (as decimal, e.g., 0.07 for 7%)
        years: how many years to simulate

    Returns:
        yearly_values: list of portfolio values for each year
    """
    amount = initial_amount
    yearly_values = [amount]  # Start with year 0

    # Simulate each year
    for year in range(years):
        amount = amount * (1 + annual_return)
        yearly_values.append(amount)

    return yearly_values


# ============================================
# PART 2: Run the simulations
# ============================================

print("="*70)
print("INVESTMENT COMPARISON TOOL")
print("="*70)
print("\nScenario: You have $5,000 to invest for 20 years")
print("Option A: Savings account at 2% annual return")
print("Option B: Stock market index fund at 7% annual return\n")

# Settings
initial_investment = 5000
years_to_simulate = 20

# Run both simulations
strategy_a = investment_simulation(initial_investment, 0.02, years_to_simulate)  # Conservative
strategy_b = investment_simulation(initial_investment, 0.07, years_to_simulate)  # Aggressive


# ============================================
# PART 3: Display detailed comparison
# ============================================

print("="*70)
print("YEAR-BY-YEAR COMPARISON")
print("="*70)
print(f"\n{'Year':>4} | {'Savings (2%)':>15} | {'Stocks (7%)':>15} | {'Difference':>15}")
print("-"*70)

for year in range(0, years_to_simulate + 1, 2):  # Show every other year to save space
    savings_value = strategy_a[year]
    stock_value = strategy_b[year]
    difference = stock_value - savings_value

    print(f"{year:4d} | ${savings_value:>13,.0f} | ${stock_value:>13,.0f} | ${difference:>13,.0f}")

print("="*70)


# ============================================
# PART 4: Summary statistics
# ============================================

print("\nFINAL RESULTS:")
print("-"*70)

final_savings = strategy_a[-1]  # Last value in the list
final_stocks = strategy_b[-1]
total_difference = final_stocks - final_savings
percent_better = (final_stocks / final_savings - 1) * 100

print(f"After {years_to_simulate} years:")
print(f"  Savings value:        ${final_savings:>13,.0f}")
print(f"  Stock value:          ${final_stocks:>13,.0f}")
print(f"  Extra gain with stocks: ${total_difference:>13,.0f}")
print(f"  Stock outperformance: {percent_better:>13.1f}%")

print("="*70)


# ============================================
# CHECKPOINT 1: Basic simulation ✓
# The above code should run without errors
# ============================================


# ============================================
# CHECKPOINT 2: Test with different rates
# ============================================

print("\n" + "="*70)
print("WHAT IF RATES WERE DIFFERENT?")
print("="*70)

# TODO: Change these values and see what happens
conservative_rate = 0.03  # 3% instead of 2%
aggressive_rate = 0.06    # 6% instead of 7%

print(f"\nScenario: Conservative at {conservative_rate*100}%, Aggressive at {aggressive_rate*100}%\n")

alt_strategy_a = investment_simulation(initial_investment, conservative_rate, years_to_simulate)
alt_strategy_b = investment_simulation(initial_investment, aggressive_rate, years_to_simulate)

alt_final_a = alt_strategy_a[-1]
alt_final_b = alt_strategy_b[-1]
alt_difference = alt_final_b - alt_final_a

print(f"Conservative: ${alt_final_a:,.0f}")
print(f"Aggressive:   ${alt_final_b:,.0f}")
print(f"Difference:   ${alt_difference:,.0f}")


# ============================================
# CHECKPOINT 3: Add a third strategy
# ============================================

print("\n" + "="*70)
print("ADD A THIRD STRATEGY: REAL ESTATE AT 5%")
print("="*70 + "\n")

# TODO: Create a third strategy for real estate with 5% return
real_estate_values = investment_simulation(initial_investment, 0.05, years_to_simulate)
real_estate_final = real_estate_values[-1]

print(f"{'Year':>4} | {'Savings':>12} | {'Real Estate':>12} | {'Stocks':>12}")
print("-"*70)

for year in range(0, years_to_simulate + 1, 5):  # Every 5 years
    print(f"{year:4d} | ${strategy_a[year]:>10,.0f} | ${real_estate_values[year]:>10,.0f} | ${strategy_b[year]:>10,.0f}")

print("-"*70)
print(f"Final: ${final_savings:>10,.0f} | ${real_estate_final:>10,.0f} | ${final_stocks:>10,.0f}")
print("="*70)


# ============================================
# CHECKPOINT 4: Find when stocks beat savings
# ============================================

print("\n" + "="*70)
print("WHEN DO STOCKS BEAT SAVINGS?")
print("="*70 + "\n")

# Go through year by year until stocks > savings
breakeven_year = 0
for year in range(len(strategy_b)):
    if strategy_b[year] > strategy_a[year]:
        breakeven_year = year
        break

print(f"Stock portfolio exceeds savings at Year {breakeven_year}")
print(f"  Savings: ${strategy_a[breakeven_year]:,.0f}")
print(f"  Stocks:  ${strategy_b[breakeven_year]:,.0f}")
print(f"  Advantage: ${strategy_b[breakeven_year] - strategy_a[breakeven_year]:,.0f}")


# ============================================
# CHALLENGE 1: Add 20% market crash
# ============================================

print("\n" + "="*70)
print("WHAT IF THE MARKET CRASHED 20% IN YEAR 5?")
print("="*70 + "\n")

# Simulate stocks with a crash in year 5
strategy_b_with_crash = strategy_b.copy()  # Copy the original list
crash_year = 5
strategy_b_with_crash[crash_year] = strategy_b_with_crash[crash_year] * 0.80  # 20% loss

# But it recovers in following years
for year in range(crash_year + 1, len(strategy_b_with_crash)):
    growth_rate = 0.07
    strategy_b_with_crash[year] = strategy_b_with_crash[year - 1] * (1 + growth_rate)

final_with_crash = strategy_b_with_crash[-1]

print(f"Original stocks (no crash): ${final_stocks:,.0f}")
print(f"Stocks with 20% crash in year 5: ${final_with_crash:,.0f}")
print(f"Loss from crash: ${final_stocks - final_with_crash:,.0f}")
print(f"Still {(final_with_crash / final_savings - 1) * 100:.0f}% better than savings!")


# ============================================
# CHALLENGE 2: Interactive "what-if" analysis
# ============================================

print("\n" + "="*70)
print("EXPLORE MORE SCENARIOS")
print("="*70)
print("\nYou can modify the code above to test:")
print("  • What if you started with $10,000 instead of $5,000?")
print("  • What if you invested for 30 years instead of 20?")
print("  • What if interest rates rise (3% savings, 8% stocks)?")
print("  • What's the break-even between three strategies?")
print("\nTry changing the numbers and running again!")

