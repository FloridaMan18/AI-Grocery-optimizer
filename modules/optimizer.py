import pandas as pd

def find_cheapest_store(cart_items, df):
    filtered = df[df['item'].isin(cart_items)]
    total_prices = (
        filtered.groupby('store_name')['price']
        .sum()
        .sort_values()
        .reset_index()
    )
    return total_prices
