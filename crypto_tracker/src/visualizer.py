# src/visualizer.py


import os
import pandas as pd
import matplotlib
from datetime import datetime

# ✅ Force Matplotlib to use a safe backend that works everywhere
os.environ["MPLBACKEND"] = "TkAgg"
try:
    matplotlib.use("TkAgg")  # GUI backend (popup window)
except Exception:
    matplotlib.use("Agg")    # Fallback backend (no popup, but saves file)

import matplotlib.pyplot as plt


def plot_price_trend(csv_file: str = "data/crypto_data.csv", coin_name: str = "Bitcoin"):
    """Read CSV data and plot the price trend of a selected cryptocurrency."""

    # 1️⃣ Check if the CSV file exists
    if not os.path.exists(csv_file):
        print(f"❌ File not found: {csv_file}")
        print("Run main.py first to generate crypto_data.csv.")
        return

    # 2️⃣ Read CSV
    try:
        df = pd.read_csv(csv_file)
    except Exception as e:
        print(f"❌ Failed to read CSV: {e}")
        return

    # 3️⃣ Validate structure
    if "Timestamp" not in df.columns or "Price" not in df.columns or "Name" not in df.columns:
        print("❌ CSV file missing required columns: Name, Price, or Timestamp")
        print("Re-run main.py to generate a proper CSV.")
        return

    # 4️⃣ Filter only rows for the chosen coin
    df = df[df["Name"].str.contains(coin_name, case=False, na=False)]
    if df.empty:
        print(f"⚠️ No data found for coin: {coin_name}")
        print("Try a different name, e.g., Ethereum or Solana.")
        return

    # 5️⃣ Convert Price and Timestamp columns
    import re

    def extract_numeric_price(value: str) -> float:
        """Extracts the first numeric value (like 62345.67) from a messy price string."""
        if not isinstance(value, str):
            return 0.0
        # Remove commas and dollar signs, then find the first valid number
        clean = re.findall(r"\d+(?:\.\d+)?", value.replace(",", ""))
        return float(clean[0]) if clean else 0.0

    # Use the function safely for every row
    df["Numeric Price"] = df["Price"].apply(extract_numeric_price)
    df["Timestamp"] = pd.to_datetime(df["Timestamp"], errors="coerce")
    df = df.sort_values("Timestamp")

    # 6️⃣ Plot chart
    plt.figure(figsize=(10, 5))
    plt.plot(df["Timestamp"], df["Numeric Price"], marker="o", linestyle="-", color="blue")
    plt.title(f"{coin_name} Price Trend Over Time", fontsize=14)
    plt.xlabel("Time")
    plt.ylabel("Price (USD)")
    plt.grid(True)
    plt.tight_layout()

    # 7️⃣ Save and show chart
    os.makedirs("data", exist_ok=True)
    save_path = "data/chart_output.png"
    plt.savefig(save_path)
    print(f"✅ Chart saved successfully at: {save_path}")

    # Try showing popup window (if supported)
    try:
        plt.show(block=True)
        print("✅ Chart window opened. Close it to continue.")
    except Exception:
        print("⚠️ Popup window not supported on this system.")
        print(f"✅ Chart still saved at: {save_path}")


if __name__ == "__main__":
    # You can change 'Bitcoin' to any other coin name present in your CSV.
    plot_price_trend("data/crypto_data.csv", coin_name="BTC")
