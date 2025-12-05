# src/data_handler.py
import pandas as pd
from datetime import datetime
import os
import re


def _convert_price(price_str: str) -> float:
    """Convert price like '$62,345.67' into a float 62345.67"""
    price_str = re.sub(r'[^0-9.,]', '', price_str)
    try:
        return float(price_str.replace(',', ''))
    except ValueError:
        return 0.0


def _convert_change(change_str: str) -> float:
    """Convert change like '+1.23%' or '-0.87%' into float 1.23 or -0.87"""
    change_str = change_str.replace('%', '').strip()
    try:
        return float(change_str)
    except ValueError:
        return 0.0


def filter_by_price(df: pd.DataFrame, min_price: float = 0) -> pd.DataFrame:
    """Return only rows where Price ≥ min_price."""
    df = df.copy()
    df['Numeric Price'] = df['Price'].apply(_convert_price)
    return df[df['Numeric Price'] >= min_price]


def filter_by_change(df: pd.DataFrame, min_change: float = 0) -> pd.DataFrame:
    """Return only rows where 24h Change ≥ min_change."""
    df = df.copy()
    df['Numeric Change'] = df['24h Change'].apply(_convert_change)
    return df[df['Numeric Change'] >= min_change]


def save_to_csv(df: pd.DataFrame, filename: str = "data/crypto_data.csv"):
    """Append DataFrame to CSV with a Timestamp column."""
    df = df.copy()
    df["Timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    os.makedirs(os.path.dirname(filename), exist_ok=True)

    if os.path.exists(filename):
        df.to_csv(filename, mode="a", header=False, index=False)
    else:
        df.to_csv(filename, index=False)
    print(f"✅ Data saved to {filename}")
