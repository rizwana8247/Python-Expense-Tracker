import streamlit as st
from datetime import date

st.set_page_config(page_title="Expense Tracker", page_icon="💰")

st.title("💰 Python Expense Tracker")
st.write("Track and manage your daily expenses.")

if "expenses" not in st.session_state:
    st.session_state.expenses = []

with st.form("expense_form"):
    amount = st.number_input("Enter amount (₹)", min_value=0.0)
    category = st.selectbox(
        "Category", ["Food", "Travel", "Shopping", "Education", "Other"]
    )
    note = st.text_input("Enter note")
    submitted = st.form_submit_button("Add Expense")

    if submitted and amount > 0:
        st.session_state.expenses.append({
            "Date": str(date.today()),
            "Amount (₹)": amount,
            "Category": category,
            "Note": note
        })
        st.success("Expense added successfully!")

st.subheader("Your Expenses")

if st.session_state.expenses:
    st.dataframe(st.session_state.expenses)
    total = sum(item["Amount (₹)"] for item in st.session_state.expenses)
    st.metric("Total Expenses", f"₹{total:.2f}")
else:
    st.info("No expenses added yet.")