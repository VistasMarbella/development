import streamlit as st
import pyodbc
from datetime import datetime

# Connect to Access DB
db_file = r"C:\Users\azcor\OneDrive\Mexico Rentals\VistasMarbella_Rentals.accdb"
conn_str = (
    r"Driver={Microsoft Access Driver (*.mdb, *.accdb)};"
    rf"DBQ={db_file};"
)
conn = pyodbc.connect(conn_str)
cursor = conn.cursor()

# Load customers
cursor.execute("SELECT HOUSEHOLD_ID, NAME FROM CUSTOMERS")
customers = cursor.fetchall()
customer_dict = {row[1]: row[0] for row in customers}

st.title("Customer Orders Viewer")

# Select customer
selected_customer = st.selectbox("Select Customer", list(customer_dict.keys()))

if selected_customer:
    household_id = customer_dict[selected_customer]

    # Query orders from your Access query/table
    cursor.execute("""
        SELECT Order_ID, SOURCE, APT_NAME, START, END
        FROM QryOrders
        WHERE HOUSEHOLD_ID = ?
    """, household_id)

    orders = cursor.fetchall()

    if not orders:
        st.write("No orders found.")
    else:
        # Display orders in a table
        order_list = []
        for o in orders:
            order_list.append({
                "Order ID": o.Order_ID,
                "Source": o.SOURCE,
                "Apartment": o.APT_NAME,
                "Start": o.START.strftime("%Y-%m-%d") if isinstance(o.START, datetime) else o.START,
                "End": o.END.strftime("%Y-%m-%d") if isinstance(o.END, datetime) else o.END,
            })
        st.table(order_list)

conn.close()
