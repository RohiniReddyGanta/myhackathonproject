import streamlit as st
import requests
import pandas as pd
import plotly.express as px

# Base URL of your backend API
BASE_URL = "http://localhost:5000/api/stocks"

st.set_page_config(page_title="Stock Manager", layout="wide")

st.title("📊 Stock Management Dashboard")

# Sidebar navigation
menu = ["Add Stock", "Update Stock", "Delete Stock", "View Stocks"]
choice = st.sidebar.radio("Choose an operation", menu)

# ----------------- Add Stock -----------------
if choice == "Add Stock":
    st.subheader("➕ Add a New Stock")
    name = st.text_input("Stock Name")
    symbol = st.text_input("Stock Symbol")  # new field
    price = st.number_input("Price", min_value=0.0, step=0.01)
    quantity = st.number_input("Quantity", min_value=1, step=1)  # new field

    if st.button("Add"):
        payload = {
            "name": name,
            "symbol": symbol,
            "price": price,
            "quantity": quantity
        }
        res = requests.post(BASE_URL, json=payload)
        st.write("Sent payload:", payload)  # debug
        st.write("Response:", res.text)     # debug

        if res.status_code == 201:
            st.success("✅ Stock added successfully!")
        else:
            st.error("❌ Failed to add stock.")

# ----------------- Update Stock -----------------
elif choice == "Update Stock":
    st.subheader("✏️ Update Stock Price")
    stock_id = st.text_input("Enter Stock ID")
    new_price = st.number_input("New Price", min_value=0.0, step=0.01)
    if st.button("Update"):
        res = requests.put(f"{BASE_URL}/{stock_id}", json={"price": new_price})
        if res.status_code == 200:
            st.success("Stock updated successfully!")
        else:
            st.error("Failed to update stock.")

# ----------------- Delete Stock -----------------
elif choice == "Delete Stock":
    st.subheader("🗑️ Delete Stock")
    stock_id = st.text_input("Enter Stock ID")
    if st.button("Delete"):
        res = requests.delete(f"{BASE_URL}/{stock_id}")
        if res.status_code == 200:
            st.success("Stock deleted successfully!")
        else:
            st.error("Failed to delete stock.")

# ----------------- View Stocks -----------------
elif choice == "View Stocks":
    st.subheader("📋 All Stocks")
    res = requests.get(BASE_URL)
    if res.status_code == 200:
        stocks = res.json()

        if stocks:
            df = pd.DataFrame(stocks)

            # Show table
            st.dataframe(df)

            # --- Charts ---
            st.markdown("### 📈 Stock Prices")
            fig_price = px.bar(df, x="symbol", y="price", color="symbol", title="Stock Prices by Symbol")
            st.plotly_chart(fig_price, use_container_width=True)

            st.markdown("### 📦 Stock Quantities")
            fig_qty = px.pie(df, names="symbol", values="quantity", title="Stock Quantity Distribution")
            st.plotly_chart(fig_qty, use_container_width=True)

            st.markdown("### ⏳ Price Trend (if multiple updates)")
            if "updatedAt" in df.columns:
                df["updatedAt"] = pd.to_datetime(df["updatedAt"])
                fig_trend = px.line(df, x="updatedAt", y="price", color="symbol", title="Stock Price Trend")
                st.plotly_chart(fig_trend, use_container_width=True)
        else:
            st.info("No stocks available yet.")
    else:
        st.error("Failed to fetch stocks.")
