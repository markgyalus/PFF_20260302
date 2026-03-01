"""
Exercise 5: Interactive Investment Dashboard - Streamlit App
============================================================

This is an advanced interactive visualization tool that builds on 04_investment_comparison.py.
We'll create a web dashboard using Streamlit to visualize investment scenarios.

Concepts used:
- Functions
- Lists & Dictionaries
- Loops
- Conditional statements
- External libraries (Streamlit, Pandas, Matplotlib/Plotly)
- Interactive UI components

To run this app, use:
    streamlit run 05_investment_dashboard.py

"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# ============================================
# PAGE CONFIGURATION
# ============================================

st.set_page_config(
    page_title="Investment Dashboard",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Add custom CSS for better styling
st.markdown("""
    <style>
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    </style>
    """, unsafe_allow_html=True)


# ============================================
# HELPER FUNCTION: Investment Simulation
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


def create_comparison_dataframe(strategies_dict, years):
    """
    Create a DataFrame from multiple investment strategies.

    Parameters:
        strategies_dict: Dictionary of {strategy_name: yearly_values_list}
        years: number of years

    Returns:
        df: pandas DataFrame with years and strategy values
    """
    data = {"Year": list(range(years + 1))}
    data.update(strategies_dict)
    return pd.DataFrame(data)


# ============================================
# PAGE TITLE & DESCRIPTION
# ============================================

st.title("📈 Investment Comparison Dashboard")
st.markdown("""
    This interactive tool lets you compare different investment strategies over time.
    Adjust the parameters to see how different initial investments and return rates
    affect your portfolio growth.
""")

st.divider()


# ============================================
# SIDEBAR: USER INPUTS
# ============================================

st.sidebar.header("⚙️ Settings")
st.sidebar.markdown("---")

# Basic parameters
st.sidebar.subheader("Investment Parameters")
initial_investment = st.sidebar.slider(
    "Initial Investment ($)",
    min_value=100,
    max_value=100000,
    value=5000,
    step=500,
    help="How much money do you want to invest initially?"
)

years = st.sidebar.slider(
    "Investment Period (Years)",
    min_value=1,
    max_value=50,
    value=20,
    step=1,
    help="How many years do you want to simulate?"
)

st.sidebar.markdown("---")
st.sidebar.subheader("Return Rates (%)")

# Savings Account rate (constant)
savings_rate = st.sidebar.slider(
    "Savings Account",
    min_value=0.0,
    max_value=10.0,
    value=2.0,
    step=0.1,
    help="Annual return rate for savings account (constant)"
) / 100

# Bonds rate (constant)
bonds_rate = st.sidebar.slider(
    "Bonds",
    min_value=0.0,
    max_value=10.0,
    value=4.0,
    step=0.1,
    help="Annual return rate for bonds (constant)"
) / 100

# Stock Market: Choose between constant or variable returns
st.sidebar.markdown("---")
stocks_return_type = st.sidebar.radio(
    "Stock Market Returns",
    options=["Constant Rate", "Variable (Year-by-Year)"],
    help="Constant: same return every year. Variable: different return each year."
)

# Initialize variables
stocks_rate = 0.07  # Default value
stocks_rates_per_year = None

if stocks_return_type == "Constant Rate":
    stocks_rate = st.sidebar.slider(
        "Stock Market Index Rate",
        min_value=-20.0,
        max_value=20.0,
        value=7.0,
        step=0.5,
        help="Annual return rate for stock market (constant)"
    ) / 100
else:
    st.sidebar.info("""
    📊 Enter a return rate for each year below.
    
    Negative values represent market losses.
    """)

    # Initialize session state for year-by-year returns
    if "stocks_yearly_returns" not in st.session_state:
        # Set up initial defaults for all years (pre-allocate all 50 possible years)
        st.session_state.stocks_yearly_returns = {year: 7.0 for year in range(1, 51)}

    stocks_rates_per_year = {}

    # Create input fields for each year
    for year in range(1, years + 1):
        year_return = st.sidebar.slider(
            f"Year {year} Return (%)",
            min_value=-50.0,
            max_value=50.0,
            value=st.session_state.stocks_yearly_returns.get(year, 7.0),
            step=0.5,
            key=f"year_{year}_return",
            help=f"Annual return rate for year {year}"
        )

        # Store the value (slider returns percentage, convert to decimal)
        stocks_rates_per_year[year] = year_return / 100
        # Update session state for persistence
        st.session_state.stocks_yearly_returns[year] = year_return

# ============================================
# RUN SIMULATIONS
# ============================================

# Base simulations
strategy_savings = investment_simulation(initial_investment, savings_rate, years)
strategy_bonds = investment_simulation(initial_investment, bonds_rate, years)

# Stock market simulation - handle both constant and variable returns
if stocks_rates_per_year is None:
    # Constant rate scenario
    strategy_stocks = investment_simulation(initial_investment, stocks_rate, years)
else:
    # Variable returns scenario - simulate year by year with different returns
    amount = initial_investment
    strategy_stocks = [amount]  # Year 0

    for year in range(1, years + 1):
        rate = stocks_rates_per_year.get(year, 0.07)  # Default to 7% if not set
        amount = amount * (1 + rate)
        strategy_stocks.append(amount)



# ============================================
# CREATE COMPARISON DATAFRAME
# ============================================

comparison_df = create_comparison_dataframe(
    {
        "Savings": strategy_savings,
        "Bonds": strategy_bonds,
        "Stocks": strategy_stocks,
    },
    years
)


# ============================================
# MAIN CONTENT: KEY METRICS
# ============================================

st.header("📊 Key Metrics")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Final Savings",
        f"${strategy_savings[-1]:,.0f}",
        f"${strategy_savings[-1] - initial_investment:,.0f}"
    )

with col2:
    st.metric(
        "Final Bonds",
        f"${strategy_bonds[-1]:,.0f}",
        f"${strategy_bonds[-1] - initial_investment:,.0f}"
    )

with col3:
    st.metric(
        "Final Stocks",
        f"${strategy_stocks[-1]:,.0f}",
        f"${strategy_stocks[-1] - initial_investment:,.0f}"
    )

with col4:
    best_strategy = comparison_df.iloc[-1, 1:].idxmax()
    best_value = comparison_df.iloc[-1, 1:].max()
    st.metric(
        "🏆 Best Strategy",
        best_strategy,
        f"${best_value:,.0f}"
    )

st.divider()


# ============================================
# VISUALIZATION 1: LINE CHART COMPARISON
# ============================================

st.header("📈 Portfolio Growth Over Time")

fig, ax = plt.subplots(figsize=(12, 6))

ax.plot(comparison_df["Year"], comparison_df["Savings"],
        marker="o", linewidth=2, label="Savings Account", color="#3498db")
ax.plot(comparison_df["Year"], comparison_df["Bonds"],
        marker="s", linewidth=2, label="Bonds", color="#9b59b6")
ax.plot(comparison_df["Year"], comparison_df["Stocks"],
        marker="^", linewidth=2, label="Stock Market", color="#e74c3c")

ax.set_xlabel("Year", fontsize=12, fontweight="bold")
ax.set_ylabel("Portfolio Value ($)", fontsize=12, fontweight="bold")
ax.set_title("Investment Strategies Comparison", fontsize=14, fontweight="bold")
ax.legend(fontsize=10, loc="upper left")
ax.grid(True, alpha=0.3)

# Fix Y-axis: dynamically calculate optimal spacing to prevent crowded/repeated labels
y_min, y_max = ax.get_ylim()
y_range = y_max - y_min

# Calculate tick spacing based on range
if y_range > 0:
    # Determine a nice round interval for ticks
    magnitude = 10 ** np.floor(np.log10(y_range / 5))  # Aim for ~5 ticks
    tick_interval = np.ceil(y_range / magnitude / 5) * magnitude

    # Create custom tick positions
    y_ticks = np.arange(np.floor(y_min / tick_interval) * tick_interval,
                        y_max + tick_interval,
                        tick_interval)
    ax.set_yticks(y_ticks)

ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f"${x/1000:.0f}K"))

plt.tight_layout()
st.pyplot(fig)


# ============================================
# VISUALIZATION 2: FINAL VALUE COMPARISON
# ============================================

st.header("💰 Final Portfolio Comparison")

col1, col2 = st.columns([2, 1])

with col1:
    # Bar chart
    fig2, ax2 = plt.subplots(figsize=(10, 5))

    strategies = ["Savings", "Bonds", "Stocks"]
    final_values = [
        strategy_savings[-1],
        strategy_bonds[-1],
        strategy_stocks[-1],
    ]
    colors = ["#3498db", "#9b59b6", "#e74c3c"]

    bars = ax2.bar(strategies, final_values, color=colors, alpha=0.8, edgecolor="black", linewidth=1.5)

    # Add value labels on bars
    for bar, value in zip(bars, final_values):
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height,
                f"${value:,.0f}",
                ha="center", va="bottom", fontsize=11, fontweight="bold")

    ax2.set_ylabel("Final Value ($)", fontsize=12, fontweight="bold")
    ax2.set_title(f"Final Portfolio Value After {years} Years", fontsize=14, fontweight="bold")

    # Dynamic Y-axis spacing to prevent crowded labels
    y_min, y_max = ax2.get_ylim()
    y_range = y_max - y_min
    if y_range > 0:
        magnitude = 10 ** np.floor(np.log10(y_range / 5))
        tick_interval = np.ceil(y_range / magnitude / 5) * magnitude
        y_ticks = np.arange(np.floor(y_min / tick_interval) * tick_interval,
                            y_max + tick_interval,
                            tick_interval)
        ax2.set_yticks(y_ticks)

    ax2.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f"${x/1000:.0f}K"))
    ax2.grid(True, alpha=0.3, axis="y")

    plt.tight_layout()
    st.pyplot(fig2)

with col2:
    st.subheader("Gains Summary")
    st.write(f"**Savings:** ${strategy_savings[-1] - initial_investment:,.0f}")
    st.write(f"**Bonds:** ${strategy_bonds[-1] - initial_investment:,.0f}")
    st.write(f"**Stocks:** ${strategy_stocks[-1] - initial_investment:,.0f}")

    # Which is best?
    gains = {
        "Savings": strategy_savings[-1] - initial_investment,
        "Bonds": strategy_bonds[-1] - initial_investment,
        "Stocks": strategy_stocks[-1] - initial_investment,
    }
    best = max(gains, key=gains.get)

    st.success(f"🏆 **Best:** {best}")


# ============================================
# VISUALIZATION 3: PERCENTAGE GROWTH
# ============================================

st.header("📊 Percentage Return")

col1, col2 = st.columns([2, 1])

with col1:
    fig3, ax3 = plt.subplots(figsize=(10, 5))

    pct_returns = [
        ((strategy_savings[-1] / initial_investment) - 1) * 100,
        ((strategy_bonds[-1] / initial_investment) - 1) * 100,
        ((strategy_stocks[-1] / initial_investment) - 1) * 100,
    ]

    bars = ax3.bar(strategies, pct_returns, color=colors, alpha=0.8, edgecolor="black", linewidth=1.5)

    # Add percentage labels
    for bar, pct in zip(bars, pct_returns):
        height = bar.get_height()
        ax3.text(bar.get_x() + bar.get_width()/2., height,
                f"{pct:.0f}%",
                ha="center", va="bottom", fontsize=11, fontweight="bold")

    ax3.set_ylabel("Total Return (%)", fontsize=12, fontweight="bold")
    ax3.set_title(f"Total Return After {years} Years", fontsize=14, fontweight="bold")

    # Dynamic Y-axis spacing to prevent crowded labels
    y_min, y_max = ax3.get_ylim()
    y_range = y_max - y_min
    if y_range > 0:
        magnitude = 10 ** np.floor(np.log10(y_range / 5))
        tick_interval = np.ceil(y_range / magnitude / 5) * magnitude
        y_ticks = np.arange(np.floor(y_min / tick_interval) * tick_interval,
                            y_max + tick_interval,
                            tick_interval)
        ax3.set_yticks(y_ticks)

    ax3.grid(True, alpha=0.3, axis="y")

    plt.tight_layout()
    st.pyplot(fig3)

with col2:
    st.subheader("Return %")
    st.write(f"**Savings:** {pct_returns[0]:.1f}%")
    st.write(f"**Bonds:** {pct_returns[1]:.1f}%")
    st.write(f"**Stocks:** {pct_returns[2]:.1f}%")


# ============================================
# DATA TABLE
# ============================================

st.header("📋 Detailed Year-by-Year Data")

st.markdown("""
    The table below shows the portfolio value for each year across all three strategies.
    You can sort and search the data.
""")

# Format the dataframe for display
display_df = comparison_df.copy()
display_df["Savings"] = display_df["Savings"].apply(lambda x: f"${x:,.0f}")
display_df["Bonds"] = display_df["Bonds"].apply(lambda x: f"${x:,.0f}")
display_df["Stocks"] = display_df["Stocks"].apply(lambda x: f"${x:,.0f}")

st.dataframe(display_df, use_container_width=True)


# ============================================
# INSIGHTS & ANALYSIS
# ============================================

st.divider()
st.header("💡 Key Insights")

# Find when stocks beat bonds and savings
stocks_beats_bonds_year = None
stocks_beats_savings_year = None

for year in range(len(comparison_df)):
    if strategy_stocks[year] > strategy_bonds[year] and stocks_beats_bonds_year is None:
        stocks_beats_bonds_year = year
    if strategy_stocks[year] > strategy_savings[year] and stocks_beats_savings_year is None:
        stocks_beats_savings_year = year

col1, col2, col3 = st.columns(3)

with col1:
    if stocks_beats_savings_year is not None:
        st.info(f"""
        **📊 Stocks vs Savings**
        
        Stocks outperformed savings starting in Year {stocks_beats_savings_year}
        """)
    else:
        st.info("Stocks haven't outperformed savings in this timeframe")

with col2:
    if stocks_beats_bonds_year is not None:
        st.info(f"""
        **📊 Stocks vs Bonds**
        
        Stocks outperformed bonds starting in Year {stocks_beats_bonds_year}
        """)
    else:
        st.info("Stocks haven't outperformed bonds in this timeframe")

with col3:
    avg_annual_return_stocks = ((strategy_stocks[-1] / initial_investment) ** (1/years) - 1) * 100
    st.info(f"""
    **📊 Average Annual Return**
    
    Stocks: {avg_annual_return_stocks:.2f}% per year
    """)

# Find best and worst years for stocks if using variable returns
if stocks_rates_per_year is not None:
    best_year = max(stocks_rates_per_year, key=stocks_rates_per_year.get)
    worst_year = min(stocks_rates_per_year, key=stocks_rates_per_year.get)
    best_return = stocks_rates_per_year[best_year] * 100
    worst_return = stocks_rates_per_year[worst_year] * 100

    st.warning(f"""
    📊 **Stock Market Volatility**
    
    - **Best Year**: Year {best_year} with {best_return:+.1f}% return
    - **Worst Year**: Year {worst_year} with {worst_return:+.1f}% return
    - **Range**: {best_return - worst_return:.1f} percentage points
    
    This illustrates real-world market volatility!
    """)

st.divider()


# ============================================
# EDUCATIONAL NOTES
# ============================================

st.header("📚 Learning Points")

st.markdown("""
    ### What You Learned:
    
    1. **Compound Interest**: Money grows faster over time due to earning returns on returns
    2. **Market Volatility**: Stock returns vary year-to-year, unlike bonds or savings
    3. **Risk vs. Return**: Higher average returns come with unpredictable year-to-year swings
    4. **Time Horizon**: Longer investment periods can absorb bad years and benefit from good ones
    5. **Real-World Modeling**: Markets don't return consistently - they have winners and losers
    
    ### Try These Scenarios:
    
    **Constant Returns Mode:**
    - 📈 **Optimistic**: High stock returns (10%+) over 30 years
    - 📉 **Conservative**: Low stock returns (3%) for short periods (5 years)
    - 🎯 **Balanced**: Compare ~7% stocks with lower-risk bonds
    
    **Variable Returns Mode (Real-World):**
    - 🚀 **Growth Story**: Set Year 1: 6%, Year 2: 4%, Year 3: -1%, Year 4: 8%
    - 📊 **Bull & Bear**: Years 1-5: 10%, Years 6-7: -5%, Years 8-10: 12%
    - 🔄 **Recovery Cycle**: Year 1: -15% (crash), Year 2: 5%, Year 3+: 7%
    
    ### Real-World Applications:
    
    This type of analysis is used by:
    - Financial advisors planning retirement with realistic market assumptions
    - Investment firms stress-testing portfolios against different scenarios
    - Students learning how markets actually behave
    - Anyone planning long-term financial goals with realistic expectations
    
    ### Key Insight:
    
    Notice how even with negative years, a well-timed long-term investment can recover!
    This teaches the value of:
    - **Diversification** (mix of savings, bonds, stocks)
    - **Time Horizon** (longer periods absorb short-term losses)
    - **Patience** (not panic-selling during down years)
""")

st.divider()

# Footer
st.markdown("""
    ---
    **Interactive Investment Dashboard** | Built with Streamlit for Python for Finance Session
    
    *This is an educational tool. Always consult with qualified financial advisors before making real investment decisions.*
""")

