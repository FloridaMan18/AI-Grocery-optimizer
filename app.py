import streamlit as st
import pandas as pd
from modules.optimizer import find_cheapest_store

st.title("🛒 AI Grocery Price Optimizer")

df = pd.read_csv("data/grocery_prices.csv")

cart_items = st.multiselect("Select grocery items:", df['item'].unique())
membership = st.checkbox("Include Membership Prices")

if membership and 'member_price' in df.columns:
    df['price'] = df['member_price']

if st.button("Find Cheapest Store") and cart_items:
    results = find_cheapest_store(cart_items, df)
    st.dataframe(results)
    st.success(f"Cheapest store: {results.iloc[0]['store_name']} - ${results.iloc[0]['price']:.2f}")
