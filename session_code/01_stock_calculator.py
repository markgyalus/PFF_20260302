"""
Exercise 1: Stock Portfolio Calculator
=====================================

This is a simple program to calculate the total value of stock holdings.

Concepts covered:
- Variables
- Data types (strings, integers, floats)
- Basic arithmetic
- Print statements
"""

# ============================================
# BEGINNER LEVEL - Follow along with instructor
# ============================================

# Variables: storing information with a name
stock_name = "Apple"  # This is a STRING (text)
shares_owned = 10     # This is an INTEGER (whole number)
price_per_share = 150.50  # This is a FLOAT (decimal number)

# Calculate total value by multiplying
total_value = shares_owned * price_per_share

# Print our results
print(f"You own {shares_owned} shares of {stock_name}")
print(f"Price per share: ${price_per_share}")
print(f"Total value: ${total_value}")


# ============================================
# EXERCISE 1A: Modify the code above
# ============================================
# TODO: Change the stock_name, shares_owned, and price_per_share to your own values
# Then run the code. What's your new total value?


# ============================================
# INTERMEDIATE LEVEL - Multiple stocks
# ============================================

print("\n" + "="*50)
print("PORTFOLIO WITH MULTIPLE STOCKS")
print("="*50 + "\n")

# Your portfolio: 3 different stocks
stock1_name = "Apple"
stock1_shares = 5
stock1_price = 150.00

stock2_name = "Google"
stock2_shares = 3
stock2_price = 140.00

stock3_name = "Microsoft"
stock3_shares = 2
stock3_price = 380.00

# Calculate each position
position1_value = stock1_shares * stock1_price
position2_value = stock2_shares * stock2_price
position3_value = stock3_shares * stock3_price

# Calculate total portfolio
total_portfolio = position1_value + position2_value + position3_value

# Print each position
print(f"{stock1_name}: {stock1_shares} shares × ${stock1_price} = ${position1_value:,.2f}")
print(f"{stock2_name}: {stock2_shares} shares × ${stock2_price} = ${position2_value:,.2f}")
print(f"{stock3_name}: {stock3_shares} shares × ${stock3_price} = ${position3_value:,.2f}")
print(f"\nTotal Portfolio: ${total_portfolio:,.2f}")


# ============================================
# EXERCISE 1B: Add a 4th stock
# ============================================
# TODO: Add variables for stock4_name, stock4_shares, and stock4_price
# TODO: Calculate position4_value
# TODO: Update total_portfolio to include the 4th stock
# TODO: Print the 4th stock and new total


# ============================================
# CHALLENGE: What if your stocks gained 10%?
# ============================================
# Calculate a 10% gain: multiply by 1.10

gain_multiplier = 1.10
new_portfolio_value = total_portfolio * gain_multiplier
gain_amount = new_portfolio_value - total_portfolio

print(f"\n" + "="*50)
print("IF YOUR STOCKS GAIN 10%")
print("="*50)
print(f"Original value: ${total_portfolio:,.2f}")
print(f"New value: ${new_portfolio_value:,.2f}")
print(f"Gain: ${gain_amount:,.2f}")

