"""
Exercise 2: Portfolio Tracker with Lists and Loops
==================================================

This program tracks multiple stocks using lists and loops.

Concepts covered:
- Lists (arrays)
- For loops
- Indexing list elements
- Accumulating values
"""

# ============================================
# BEGINNER LEVEL - Portfolio tracker
# ============================================

# Instead of creating many variables, we can use LISTS
# A list stores multiple values in order

stock_names = ["Apple", "Google", "Microsoft"]
prices = [150.50, 140.25, 380.00]
shares = [10, 5, 2]

print("="*60)
print("PORTFOLIO TRACKER")
print("="*60 + "\n")

# We use a LOOP to go through each stock one by one
total_portfolio = 0

for i in range(len(stock_names)):
    # Get the current stock's information
    name = stock_names[i]
    price = prices[i]
    share_count = shares[i]

    # Calculate this position's value
    position_value = price * share_count

    # Add to total
    total_portfolio = total_portfolio + position_value

    # Print this stock's info
    print(f"{name:12} | {share_count:2} shares × ${price:7.2f} = ${position_value:10,.2f}")

print("-"*60)
print(f"{'TOTAL PORTFOLIO':12} | {'':11} {'':8} ${total_portfolio:10,.2f}")
print("="*60)


# ============================================
# EXERCISE 2A: Understanding the loop
# ============================================
# TODO: In your own words, explain what the loop is doing in 2-3 sentences


# ============================================
# INTERMEDIATE LEVEL - Add more stocks
# ============================================

print("\n" + "="*60)
print("ADD YOUR OWN STOCKS")
print("="*60 + "\n")

# TODO: Add a 4th stock to each list
# Example: Tesla with 3 shares at $245.00

stock_names.append("Tesla")  # Add to the list
prices.append(245.00)
shares.append(3)

# Now recalculate the portfolio with the new stock
total_portfolio = 0

for i in range(len(stock_names)):
    name = stock_names[i]
    price = prices[i]
    share_count = shares[i]
    position_value = price * share_count
    total_portfolio = total_portfolio + position_value

    print(f"{name:12} | {share_count:2} shares × ${price:7.2f} = ${position_value:10,.2f}")

print("-"*60)
print(f"{'TOTAL PORTFOLIO':12} | {'':11} {'':8} ${total_portfolio:10,.2f}")
print("="*60)


# ============================================
# CHALLENGE: Portfolio gains
# ============================================

print("\n" + "="*60)
print("WHAT IF ALL STOCKS GAINED 10%?")
print("="*60 + "\n")

# When your stocks gain 10%, multiply by 1.10
gain_multiplier = 1.10
new_total = 0

# Go through each stock and calculate its new value after 10% gain
for i in range(len(stock_names)):
    name = stock_names[i]
    price = prices[i]
    share_count = shares[i]

    # Original value
    original_value = price * share_count

    # New value after 10% gain
    new_price = price * gain_multiplier
    new_value = new_price * share_count

    # Add to total
    new_total = new_total + new_value

    # Print comparison
    gain = new_value - original_value
    print(f"{name:12} | Original: ${original_value:10,.2f} | New: ${new_value:10,.2f} | Gain: ${gain:8,.2f}")

print("-"*60)
print(f"Total Gain: ${new_total - total_portfolio:,.2f}")
print("="*60)


# ============================================
# BONUS CHALLENGE: Filter by price
# ============================================

print("\n" + "="*60)
print("FIND EXPENSIVE STOCKS (over $200)")
print("="*60 + "\n")

# TODO: Use a loop to find all stocks with price > 200
# Print only those stocks

expensive_count = 0
for i in range(len(stock_names)):
    if prices[i] > 200:
        print(f"  → {stock_names[i]} (${prices[i]})")
        expensive_count = expensive_count + 1

print(f"\nYou have {expensive_count} stocks over $200")

