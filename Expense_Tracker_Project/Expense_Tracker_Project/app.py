
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Expense Tracker",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Automated Expense Tracker & Analyzer")
st.write("Analyze your expenses, budgets and spending patterns.")

# Load expense data
uploaded_file = st.sidebar.file_uploader(
    "Upload Expense CSV",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    df = pd.read_csv("expenses.csv")

# Prepare data
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.strftime("%Y-%m")

# Expense summary
total = df["Amount"].sum()
average = df["Amount"].mean()
highest = df["Amount"].max()

st.subheader("Expense Summary")

col1, col2, col3 = st.columns(3)

col1.metric("Total Expenses", f"₹{total:,.2f}")
col2.metric("Average Expense", f"₹{average:,.2f}")
col3.metric("Highest Expense", f"₹{highest:,.2f}")

st.divider()

# Category analysis
st.subheader("Category-wise Expenses")

category_data = df.groupby("Category")["Amount"].sum()

st.bar_chart(category_data)

# Monthly analysis
st.subheader("Monthly Expenses")

monthly_data = df.groupby("Month")["Amount"].sum()

st.line_chart(monthly_data)

# Pie chart
st.subheader("Expense Distribution")

fig, ax = plt.subplots()

category_data.plot(
    kind="pie",
    autopct="%1.1f%%",
    ax=ax
)

ax.set_ylabel("")
st.pyplot(fig)

# Budget analysis
st.subheader("Monthly Budget Analysis")

budgets = {
    "Rent": 10000,
    "Food": 4000,
    "Transport": 2000,
    "Entertainment": 600,
    "Utilities": 1500,
    "Shopping": 2000
}

budget_data = df.groupby(
    ["Month", "Category"]
)["Amount"].sum().reset_index()

for _, row in budget_data.iterrows():
    category = row["Category"]
    month = row["Month"]
    actual = row["Amount"]
    budget = budgets.get(category, 0)

    if budget and actual > budget:
        st.warning(
            f"{month}: {category} is over budget by ₹{actual-budget:,.2f}"
        )

# Transaction history
st.subheader("Transaction History")

st.dataframe(df, use_container_width=True)

# Download
st.download_button(
    "Download Expense CSV",
    df.to_csv(index=False),
    file_name="expense_report.csv",
    mime="text/csv"
)

st.success("Expense Tracker Dashboard Loaded Successfully!")
