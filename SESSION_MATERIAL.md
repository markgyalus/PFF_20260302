# Python for Finance - 2 Hour Interactive Session

## Session Overview
**Duration:** ~120 minutes  
**Target Audience:** High school students with little to no Python experience  
**Learning Objectives:**
- Understand basic Python syntax and data types
- Learn how to use variables, loops, and functions
- Apply Python to real-world finance scenarios
- Build confidence in coding and problem-solving

---

## Session Outline & Timeline

### 1. Introduction & Icebreaker (5 minutes)
**Objective:** Establish rapport, explain session structure, set expectations

**Talking Points:**
- Welcome everyone! Today we're learning Python through finance scenarios you care about
- By the end of today, you'll write a program to compare investment strategies
- This is an interactive session—ask questions anytime!
- No prior coding experience needed

**Activity:**
- Quick poll: "Who has bought stock, savings account, or investment?" → Relate coding to their lives

---

### 2. Python Fundamentals: Variables & Data Types (25 minutes)
**Objective:** Understand Python basics through a stock price calculator

**Key Concepts:**
- Variables and assignment
- Data types: integers, floats, strings
- Basic arithmetic operations
- Printing output

**Live Coding Demo:**
Guide students through a simple stock price calculator. Show each line and explain what it does.

```python
# Variables and basic math
stock_name = "AAPL"  # This is a STRING (text)
shares_owned = 10    # This is an INTEGER (whole number)
price_per_share = 150.50  # This is a FLOAT (decimal number)

# Calculate total value
total_value = shares_owned * price_per_share

# Print results
print(f"You own {shares_owned} shares of {stock_name}")
print(f"Current price: ${price_per_share}")
print(f"Total portfolio value: ${total_value}")
```

**Interactive Exercise #1 - Stock Portfolio Calculator:**
Students modify the code above to:
1. Change the stock name and prices
2. Calculate total value for 3 different stocks
3. Print out results

**Key Teaching Points:**
- Variable naming: descriptive names like `shares_owned` are better than `x`
- Data types matter: `"150"` (string) vs `150` (number)
- The `f` in f-strings lets you insert variables into text
- Python is read like English from top to bottom

---

### 3. Collections & Control Flow: Portfolio Tracker (20 minutes)
**Objective:** Use lists and loops to manage multiple stocks

**Key Concepts:**
- Lists (arrays)
- For loops
- Accessing list elements with indexing

**Live Coding Demo:**

```python
# Track multiple stocks using a list
stock_names = ["Apple", "Google", "Microsoft"]
prices = [150.50, 140.25, 380.00]
shares = [10, 5, 2]

# Loop through and calculate total value
print("=== Your Portfolio ===")
total_portfolio = 0

for i in range(len(stock_names)):
    value = prices[i] * shares[i]
    total_portfolio = total_portfolio + value
    print(f"{stock_names[i]}: {shares[i]} shares × ${prices[i]} = ${value}")

print(f"\nTotal Portfolio Value: ${total_portfolio}")
```

**Interactive Exercise #2 - Add More Stocks:**
Students modify the code to:
1. Add a 4th stock to each list
2. Understand what the loop is doing (explain in plain language)
3. Calculate what their portfolio would be if all stocks gained 10%

**Key Teaching Points:**
- Lists store multiple values in order
- Loops repeat code for each item in a list
- Indexing: `stock_names[0]` gets the first stock
- Loops save time and reduce copy-paste errors

---

### 4. Functions & Reusability: Compound Interest Calculator (20 minutes)
**Objective:** Write functions to calculate compound interest

**Key Concepts:**
- Functions and parameters
- Return values
- Code reusability

**Live Coding Demo:**

```python
def compound_interest(principal, rate, years):
    """
    Calculate the final amount with compound interest.
    
    principal: starting amount ($)
    rate: annual interest rate (as decimal, e.g., 0.05 for 5%)
    years: number of years
    """
    final_amount = principal * (1 + rate) ** years
    return final_amount

# Test the function with different scenarios
savings_account = compound_interest(1000, 0.02, 10)
stock_investment = compound_interest(1000, 0.08, 10)

print(f"Savings account (2% for 10 years): ${savings_account:.2f}")
print(f"Stock investment (8% for 10 years): ${stock_investment:.2f}")
```

**Interactive Exercise #3 - Compare Investments:**
Students use the function to:
1. Calculate their own savings scenarios (different starting amounts)
2. Predict which will grow more: aggressive investment (10%) or safe savings (2%)
3. Ask: "How long until your money doubles?"

**Key Teaching Points:**
- Functions let you reuse code without retyping
- Parameters are inputs to the function
- `return` sends the answer back to the caller
- Comments and docstrings help explain what code does
- Formatting with `:.2f` shows 2 decimal places

---

### 5. Practical Project: Investment Comparison Tool (35 minutes)
**Objective:** Build a working program that simulates and compares two investment strategies

**Scenario:**
You have $5,000. Compare:
- **Strategy A:** Put it in savings (2% annual return)
- **Strategy B:** Buy index fund stocks (7% average annual return)

**Live Coding Demo - Step 1: Define the Function**

```python
def investment_simulation(initial_amount, annual_return, years):
    """Simulate investment growth over time."""
    amount = initial_amount
    yearly_values = [amount]  # Track year-by-year
    
    for year in range(years):
        amount = amount * (1 + annual_return)
        yearly_values.append(amount)
    
    return yearly_values

# Run simulations
years_to_simulate = 20
strategy_a = investment_simulation(5000, 0.02, years_to_simulate)  # Savings
strategy_b = investment_simulation(5000, 0.07, years_to_simulate)  # Stock index
```

**Step 2: Display Results**

```python
print("=" * 50)
print("INVESTMENT COMPARISON: $5,000 over 20 years")
print("=" * 50)

print("\nYear | Savings (2%) | Index Fund (7%) | Difference")
print("-" * 50)

for year in range(0, len(strategy_a), 5):  # Show every 5 years
    savings = strategy_a[year]
    stocks = strategy_b[year]
    difference = stocks - savings
    print(f"{year:4d} | ${savings:11,.0f} | ${stocks:14,.0f} | ${difference:10,.0f}")

print("\n" + "=" * 50)
final_savings = strategy_a[-1]
final_stocks = strategy_b[-1]
total_gain = final_stocks - final_savings

print(f"Final Savings Value:  ${final_savings:,.0f}")
print(f"Final Stock Value:    ${final_stocks:,.0f}")
print(f"Extra Gain with Stocks: ${total_gain:,.0f}")
print("=" * 50)
```

**Guided Checkpoints (students complete in steps):**

1. ✅ **Checkpoint 1:** Run the basic simulation with predefined values
2. ✅ **Checkpoint 2:** Modify values—what if returns were 3% and 6%?
3. ✅ **Checkpoint 3:** Add a third strategy (real estate at 5% return)
4. ✅ **Checkpoint 4:** Calculate the break-even year (when stocks beat savings)

**Extension Challenges (if time):**
- Add risk: what if stock market dropped 20% one year?
- Ask: "What interest rate would make savings beat stocks?"
- Visualize with a simple text graph (using asterisks)

**Key Teaching Points:**
- We're combining everything: loops, functions, lists, variables
- Real-world problems need multiple steps
- Testing with different numbers reveals patterns
- Code that's well-organized is easier to modify

---

### 6. Wrap-Up, Q&A & Resources (15 minutes)
**Objective:** Reinforce learning, answer questions, provide next steps

**Talking Points:**
- You just wrote real finance software!
- Finance jobs use Python every day for analysis, trading, modeling
- The skills you learned today (variables, loops, functions) are the foundation

**Key Concepts Summary:**
1. **Variables** store information
2. **Data types** matter (text vs. numbers)
3. **Loops** automate repetitive tasks
4. **Functions** make code reusable
5. **Lists** organize collections of data

**Q&A Session:**
- Address questions about the code
- "What interested you most?"
- "What would you build next?"

**Beginner-Friendly Resources:**
- Python.org documentation (official)
- Codecademy (interactive lessons)
- Real Python (tutorials with examples)
- Khan Academy (intro to computer science)

**Next Steps:**
- Practice daily (even 15 minutes counts!)
- Build small programs that interest you
- Finance career paths: quant analyst, data analyst, software engineer

---

## Classroom Setup Requirements

### Required:
- Computer for presenter with screen sharing
- Each student: laptop with Python 3.7+ installed OR browser access to Jupyter/Google Colab
- Text editor or IDE (VS Code, PyCharm, Thonny, or Jupyter Notebook)

### Optional but Helpful:
- Shared document (Google Doc) for students to ask questions
- Slack or Discord for Q&A
- GitHub/Replit for code sharing

### Before Session:
- Send setup instructions 1 week prior
- Test live coding environment
- Have backup plan (pre-recorded code run) if internet fails

---

## Tips for Engagement & Pacing

1. **Live Coding:** Type code while explaining, make intentional mistakes and fix them (shows debugging)
2. **Ask Questions:** "What do you think will happen?" before running code
3. **Celebrate Wins:** Point out when students get exercises right
4. **Pair Programming:** Encourage students to work in pairs if they want
5. **Multiple Difficulty Levels:** Provide beginner, intermediate, and challenge versions of exercises
6. **Real-World Context:** Keep connecting back to finance scenarios they recognize (TikTok stocks, crypto, savings)
7. **Normalize Errors:** Share your debugging process; errors are part of learning
8. **Keep Energy Up:** Mix presentation with hands-on activity every 5-10 minutes

---

## Common Pitfalls to Avoid

- ❌ Too much theory before practical examples
- ❌ Assuming prior knowledge
- ❌ Code examples that are too complex
- ❌ Ignoring students who are falling behind
- ❌ Not answering questions ("we'll cover that later" loses engagement)

---

## Notes for Instructors

- **Python Version:** Code examples assume Python 3.7+
- **IDE Preference:** Jupyter Notebook is ideal for learning (shows output immediately)
- **Finance Accuracy:** Keep examples simple; real finance is more complex but concepts transfer
- **Engagement Check:** Pause every 10-15 minutes and ask "Does this make sense?"

