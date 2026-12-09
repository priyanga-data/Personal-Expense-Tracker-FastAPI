import streamlit as st
import pandas as pd
import plotly.express as px
import json
import os

st.set_page_config(
    page_title="Personal Expense Tracker",
    page_icon="💰",
    layout = "wide"
)
FILE_NAME = "expenses.json"
if os.path.exists(FILE_NAME):
    with open(FILE_NAME,"r") as file:
        expenses = json.load(file)
        
        expenses = [
        {
            "category": item.get("category", item.get("Category")),
            "amount": item.get("amount", item.get("Amount")),
            "date": item.get("date", item.get("Date"))
        }
        for item in expenses
    ]
    for item in expenses:
        old_category = item["category"].strip().lower()

        if old_category == "food":
            item["category"] = "Food"
        elif old_category in ["travel", "teavel"]:
            item["category"] = "Travel"
        elif old_category == "shopping":
            item["category"] = "Shopping"
        elif old_category == "education":
            item["category"] = "Education"
        elif old_category == "bills":
            item["category"] = "Bills"
        elif old_category == "others":
            item["category"] = "Others"

    # Save the corrected data
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)
else:
    expenses = []

st.title ("💰Personal Expense Tracker")
st.caption("Your Personal Finance Management Dashboard")

st.markdown(
    "Track your daily spending, monitor your budget, "
    "and understand your financial habits in one place."
)

st.divider()

st.sidebar.title("Expense Tracker")
st.sidebar.write("Manage your Personal Easily")

st.subheader("Welcome To Expense Dashboard")

st.info("Start Tracking your Daily Expense Here")

st.header("Add New Expense")
with st.form("Expense_form"):
    category = st.selectbox("Select Expense category",["Food","Travel","Shopping","Education","Bills","others"])
    amount = st.number_input("Enter Expense Amount:",min_value = 0.0,step=10.0)
    date = st.date_input("select Expense Date")
    submitted = st.form_submit_button("Add Expense")
    if submitted:
        if amount >0:
            new_expense ={
                "category": category,
                "amount" : amount,
                "date" : str(date)
            }
            expenses.append(new_expense)
            with open (FILE_NAME,"w") as file:
                json.dump(expenses,file,indent=4)
            st.success("Expense added Successfully")
            
        else:
            st.error("Please enter an amount greater than zero.")

st.divider()

st.subheader("All Expenses")

if expenses:
    df = pd.DataFrame(expenses)
    df.index =range(1,len(df)+1)
   
    st.dataframe(df,width="stretch")
else:
    st.info("No Expenses found .please add an expense")

st.divider()

st.subheader("Expenses Summary")
if expenses:
    total_expenses = sum(item["amount"] for item in expenses)
    count_expenses = len(expenses)
    highest_expense = max(expenses, key=lambda x: x["amount"])
    
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "💰 Total Expenses",
            f"₹{total_expenses:,.2f}"
        )

    with col2:
        st.metric(
            "🧾 Number of Expenses",
            count_expenses
        )

    with col3:
        st.metric(
            "🏆 Highest Expense",
            f"₹{highest_expense['amount']:,.2f}"
        )

    st.caption(
        f"Highest expense category: {highest_expense['category']}"
    )

else:
    st.info("No expenses available.")

st.divider()

st.subheader("Highest Expense")
if expenses:
    highest_expense = max(expenses,key=lambda x: x["amount"])
    st.metric("Highest Amount",f"{highest_expense["amount"]:.2f}")
    st.write("Category:",highest_expense["category"])
    st.write("Date:",highest_expense["date"])
else:
    st.info("No Expense Available")

st.divider()

st.subheader("Category-Wise Expense")
if expenses:
    category_totals={}
    for item in expenses:
        category = item["category"]
        amount = item["amount"]
        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount
    col1, col2 = st.columns(2)

    with col1:
        

        category_df = pd.DataFrame(
            list(category_totals.items()),
            columns=["Category", "Total Amount"]
        )

        st.dataframe(category_df, width="stretch", hide_index=True)

    with col2:
        st.subheader("Expense Distribution")

        fig = px.pie(
            category_df,
            names="Category",
            values="Total Amount",
            hole=0.5
        )

        st.plotly_chart(fig, use_container_width=True)

else:
    st.info("No expenses available.")

st.divider()


st.subheader("Delete Expense")
if expenses:
    expense_option = [
        f"{item['category']}-₹{item['amount']} - {item['date']}"
        for item in expenses
    ]
    selected_expense=st.selectbox("select expense to delete",expense_option)
    if st.button("Delete expense"):
        selected_index = expense_option.index(selected_expense)
        expenses.pop(selected_index)
        with open(FILE_NAME,"w")as file:
            json.dump(expenses,file,indent=4)
        st.success("Expense deleted successfully")
        st.rerun()
else:
    st.info("No expense are available")

st.divider()


st.subheader("Filter Expenses by Category")

if expenses:

    selected_category = st.selectbox(
        "Select Category",
        ["All", "Food", "Travel", "Shopping", "Education", "Bills", "Others"]
    )

    if selected_category == "All":
        filtered_expenses = expenses
    else:
        filtered_expenses = [
            item for item in expenses
            if item["category"] == selected_category
        ]

    df_filtered = pd.DataFrame(filtered_expenses)

    st.dataframe(df_filtered, width="stretch")

else:
    st.info("No expenses available to filter.")

st.divider()

st.subheader("📁Download expense Report")
if expenses:
    download_df = pd.DataFrame(expenses)
    csv_data = download_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label = "Download Expenses as CSV",
        data = csv_data,
        file_name="expense_report.csv",
        mime="text/csv"
    )
else:
    st.info("No Expenses Available To Download")

st.divider()


st.subheader("Monthly Expense Summary")

if expenses:
    monthly_totals = {}

    for item in expenses:
        if item["date"] is not None:
            month = item["date"][:7]
            amount = item["amount"]

            if month in monthly_totals:
                monthly_totals[month] += amount
            else:
                monthly_totals[month] = amount

    monthly_df = pd.DataFrame(
        list(monthly_totals.items()),
        columns=["Month", "Total Expenses"]
    )

    st.dataframe(monthly_df, width="stretch")

else:
    st.info("No expenses available for monthly summary.")

st.divider()

        
st.subheader("📅Filter Expenses by Date Range")

if expenses:

    start_date = st.date_input("Select Start Date")
    end_date = st.date_input("Select End Date")

    filtered_expenses = [
        item for item in expenses
        if item["date"] is not None
        and start_date <= pd.to_datetime(item["date"]).date() <= end_date
    ]

    if filtered_expenses:
        date_df = pd.DataFrame(filtered_expenses)
        st.dataframe(date_df, width="stretch")
    else:
        st.info("No expenses found in this date range.")

else:
    st.info("No expenses available.")

st.divider()


st.subheader("Set Monthly Budget")

monthly_budget = st.number_input(
    "Enter Your Monthly Budget (₹)",
    min_value=0.0,
    step=500.0
)

if monthly_budget > 0:
    st.success(f"Your monthly budget is ₹{monthly_budget:,.2f}")
else:
    st.info("Please enter your monthly budget.")

st.divider()


st.subheader("Monthly Budget Summary")

if monthly_budget > 0:

    current_month = pd.Timestamp.today().strftime("%Y-%m")

    current_month_expenses = sum(
        item["amount"]
        for item in expenses
        if item["date"] is not None
        and item["date"][:7] == current_month
    )

    remaining_budget = monthly_budget - current_month_expenses

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("💰Monthly Budget", f"₹{monthly_budget:,.2f}")

    with col2:
        st.metric("💸Monthly Expenses", f"₹{current_month_expenses:,.2f}")

    with col3:
        st.metric("💵Remaining Budget", f"₹{remaining_budget:,.2f}")

else:
    st.info("Please set your monthly budget first.")

st.divider()


st.subheader("🚨Budget Alert")

if monthly_budget > 0:

    if current_month_expenses > monthly_budget:
        st.error("⚠️Warning! You have exceeded your monthly budget.")

    elif current_month_expenses >= monthly_budget * 0.8:
        st.warning("You have used 80% or more of your monthly budget.")

    else:
        st.success("Good job! You are within your monthly budget.")