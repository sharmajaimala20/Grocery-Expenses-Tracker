import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


FILE = "grocey_expenses.csv"


df = pd.read_csv(FILE)

st.title("Grocery Expenses Tracker")


col1, col2 = st.columns([1, 2])
with col1:
  st.subheader("Add Expense")

  date = st.date_input("Date")
  category = st.selectbox("Category", ["Food", "Transport", "Groceries", "Entertainment","Shopping", "Health","Other"])
  item = st.text_input("Item")
  amount = st.number_input("Amount", min_value=0)
  payment_mode = st.selectbox("Payment_mode",["Cash","Card","UPI","Net Banking"])
  desc = st.text_input("Description")

if st.button("Add Expense"):
    new_data = pd.DataFrame([[date, category, item, amount, payment_mode, desc]],

    columns = ["Date","Category","Item", "Amount","Payment_mode","Description"])
    df = pd.concat([df,new_data], ignore_index=True)
    df.to_csv(FILE, index=False)
    st.success("Expense Added!")

with col2:
 st.subheader("Filters")

 cat_filter = st.selectbox("Filter by Category", ["All"]+list(df["Category"].unique()))

 if cat_filter != "All":filtered_df = df[df["Category"]==cat_filter]
 else:
    filtered_df = df

 st.dataframe(filtered_df,use_container_width=True)

 total = filtered_df["Amount"].sum()
 st.write(f"Total Spending: {total}")

col3, col4, = st.columns(2)

with col3:
   st.subheader("Expenses by Category")
   cat_data = filtered_df.groupby("Category")["Amount"].sum()

   fig1, ax1 = plt.subplots()
   ax1.pie(cat_data,labels=cat_data.index,autopct="%1.1f%%")
   st.pyplot(fig1)

with col4:
   st.subheader("Spending Over Time")

   filtered_df["Date"] = pd.to_datetime(filtered_df["Date"])
   filtered_df = filtered_df.sort_values("Date")
   time_date = filtered_df.groupby("Date")["Amount"].sum().sort_index()

   fig2, ax2 = plt.subplots()
   ax2.plot(time_date.index, time_date.values, color="#007bff", linewidth=2, marker='o', markersize=6)
   ax2.fill_between(time_date.index,time_date,color='#007BFF',alpha=0.3)
   ax2.set_xlabel("Date")
   ax2.set_ylabel("Amount")
   plt.xticks(rotation=35)
   st.pyplot(fig2)

col5, col6 = st.columns([1,1])
with col5:
    st.subheader("Spending by Payment Mode")
    payment_data = filtered_df.groupby("Payment_mode")["Amount"].sum()
    fig3, ax3 = plt.subplots(figsize=(5, 3))
    
    colors = ["#007bff", "#28a745", "#ffc107", "#dc3545"]
    bars = ax3.bar(payment_data.index, payment_data.values, 
                   color=colors, width=0.5, edgecolor='white')
    
    for bar in bars:
        height = bar.get_height()
        ax3.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(height):,}', ha='center', va='bottom', fontsize=8)
    
    ax3.set_xlabel("Payment Mode")
    ax3.set_ylabel("Amount")
    ax3.set_title("Spending by Payment Mode")
    ax3.tick_params(axis='x', rotation=15)  
    ax3.spines['top'].set_visible(False)    
    ax3.spines['right'].set_visible(False) 
    
    st.pyplot(fig3)
st.set_page_config(layout="wide")

st.subheader("Overspending Alert")

budget = st.number_input("Set monthly budget",min_value=10000)

if total > budget and budget != 10000:
    st.error("You are overspending!")
elif budget !=0:
    st.success("Within budget")
