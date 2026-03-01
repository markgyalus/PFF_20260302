# Python for Finance - Quick Reference Guide

## For Students

### Python Basics Cheat Sheet

#### Variables and Data Types
```python
# Create a variable (store information)
stock_name = "Apple"      # String (text)
shares = 10               # Integer (whole number)
price = 150.50            # Float (decimal number)

# Use variables
total = shares * price
print(f"Total: ${total}")
```

#### Lists (Store Multiple Values)
```python
# Create a list
stocks = ["Apple", "Google", "Microsoft"]
prices = [150.50, 140.25, 380.00]

# Access items (remember: counting starts at 0!)
first_stock = stocks[0]      # "Apple"
first_price = prices[0]      # 150.50

# Add to list
stocks.append("Tesla")

# Get list length
print(len(stocks))            # 4
```

#### Loops (Repeat Code)
```python
# Loop through a list
for stock in stocks:
    print(stock)

# Loop with index numbers
for i in range(len(stocks)):
    print(f"{i}: {stocks[i]}")

# Loop a certain number of times
for year in range(5):
    print(f"Year {year}")
```

#### Functions (Reusable Code)
```python
# Define a function
def calculate_total(price, quantity):
    """Calculate total cost."""
    return price * quantity

# Use the function
result = calculate_total(150.50, 10)
print(f"Total: ${result}")
```

#### Conditionals (If/Else)
```python
# Check a condition
if price > 100:
    print("Expensive stock!")
elif price > 50:
    print("Moderate price")
else:
    print("Cheap stock!")
```

#### Useful Functions
```python
# Print output
print("Hello world")

# Get type of variable
print(type(shares))        # <class 'int'>

# Format currency
print(f"${price:,.2f}")    # $150.50

# Power (exponent)
result = 2 ** 3            # 8 (2 to the power of 3)
```

---

## Key Formulas for Finance

### Compound Interest
```
Final Amount = Principal × (1 + Rate)^Years
```

### Investment Returns
```
Gain = Final Value - Starting Value
Return % = (Gain / Starting Value) × 100
```

### Average Price
```
Average = Sum of all prices / Number of prices
```

---

## Common Errors & Fixes

| Error | Cause | Fix |
|-------|-------|-----|
| `NameError: name 'x' is not defined` | Variable doesn't exist yet | Spell the variable name correctly |
| `IndexError: list index out of range` | Trying to access item that doesn't exist | Remember: lists start at 0, not 1 |
| `TypeError: unsupported operand type(s)` | Mixing incompatible types | Make sure you're adding/multiplying the same types |
| `SyntaxError: invalid syntax` | Typo in code structure | Check colons, parentheses, quotes |

---

## File Locations

- **Session Material:** `SESSION_MATERIAL.md` (full notes)
- **Exercise 1:** `session_code/01_stock_calculator.py`
- **Exercise 2:** `session_code/02_portfolio_tracker.py`
- **Exercise 3:** `session_code/03_compound_interest.py`
- **Exercise 4:** `session_code/04_investment_comparison.py` (main project)

---

## Practice Ideas After Session

1. **Expense Tracker:** Create a program that tracks daily spending
2. **Savings Goal Calculator:** How long to save for something?
3. **Loan Calculator:** Calculate monthly payment and total interest
4. **Grade Calculator:** Average of test scores
5. **Simple Quiz Game:** Ask finance trivia questions

---

## Learning Resources

### Free Online
- **Codecademy** (codecademy.com) - Interactive Python lessons
- **Real Python** (realpython.com) - Detailed tutorials
- **Python.org** (python.org/about/gettingstarted) - Official guide
- **Khan Academy** - Computer science fundamentals

### Books for Beginners
- "Python Crash Course" by Eric Matthes
- "Automate the Boring Stuff with Python" by Al Sweigart (free online)

### Finance + Programming
- "A Gentle Introduction to Quantitative Finance" (YouTube playlist)
- CFA Institute educational resources

---

## Setting Up Python on Your Computer

### Windows/Mac/Linux
1. Go to **python.org**
2. Download Python 3.9 or higher
3. Run installer, check "Add to PATH"
4. Verify: Open terminal/command prompt, type `python --version`

### Editor Options
- **VS Code** (free, professional)
- **PyCharm Community** (free)
- **Thonny** (beginner-friendly)
- **Jupyter Notebook** (great for learning)

---

## Finance Career Connections

Python is used heavily in finance for:

- **Quantitative Analysis:** Building trading models
- **Risk Management:** Analyzing portfolio risk
- **Data Science:** Finding patterns in financial data
- **Algorithmic Trading:** Automated buy/sell decisions
- **Financial Reporting:** Processing large datasets

Companies using Python in finance:
- Morgan Stanley
- Goldman Sachs
- JPMorgan Chase
- Two Sigma
- Jane Street

