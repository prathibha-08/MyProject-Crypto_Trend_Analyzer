# src/live_visualizer.py
"""
Live Cryptocurrency Price Visualizer
------------------------------------
Continuously reads crypto_data.csv and updates the chart automatically.
"""

import os
import re
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from datetime import datetime

# ✅ Safe backend setup
os.environ["MPLBACKEND"] = "TkAgg"
try:
    matplotlib.use("TkAgg")
except Exception:
    matplotlib.use("Agg")

# ✅ CSV path
CSV_FILE = "data/crypto_data.csv"
COIN_NAME = "BTC"        # change to any coin in your CSV (e.g., "Bitcoin", "ETH")
REFRESH_INTERVAL = 10    # seconds between updates


def extract_numeric_price(value: str) -> float:
    """Extracts the first numeric value from messy text like '$62,000\nBTC\nBuy'."""
    if not isinstance(value, str):
        return 0.0
    clean = re.findall(r"\d+(?:\.\d+)?", value.replace(",", ""))
    return float(clean[0]) if clean else 0.0


def load_coin_data(coin: str) -> pd.DataFrame:
    """Loads the CSV and returns filtered, cleaned data for one coin."""
    if not os.path.exists(CSV_FILE):
        print(f"❌ File not found: {CSV_FILE}")
        return pd.DataFrame()

    df = pd.read_csv(CSV_FILE)

    if not {"Name", "Price", "Timestamp"}.issubset(df.columns):
        print("❌ Missing required columns in CSV.")
        return pd.DataFrame()

    df = df[df["Name"].str.contains(coin, case=False, na=False)]
    if df.empty:
        return pd.DataFrame()

    df["Numeric Price"] = df["Price"].apply(extract_numeric_price)
    df["Timestamp"] = pd.to_datetime(df["Timestamp"], errors="coerce")
    df = df.sort_values("Timestamp")
    return df


# ✅ Set up figure
fig, ax = plt.subplots(figsize=(10, 5))
plt.title(f"{COIN_NAME} Live Price Trend")
plt.xlabel("Time")
plt.ylabel("Price (USD)")
plt.grid(True)


def update(frame):
    """This function runs automatically every few seconds."""
    df = load_coin_data(COIN_NAME)
    ax.clear()
    ax.grid(True)
    ax.set_title(f"{COIN_NAME} Live Price Trend ({datetime.now().strftime('%H:%M:%S')})")
    ax.set_xlabel("Time")
    ax.set_ylabel("Price (USD)")

    if df.empty:
        ax.text(0.5, 0.5, f"No data for {COIN_NAME}", ha="center", va="center", fontsize=12)
        return

    ax.plot(df["Timestamp"], df["Numeric Price"], marker="o", color="blue", linestyle="-")

    # Save snapshot each refresh
    os.makedirs("data", exist_ok=True)
    plt.tight_layout()
    plt.savefig("data/live_chart.png")


# ✅ Animate (refresh every REFRESH_INTERVAL seconds)
ani = FuncAnimation(
    fig,
    update,
    interval=REFRESH_INTERVAL * 1000,
    cache_frame_data=False   # prevents unbounded caching warning
)

print(f"🚀 Live chart started for {COIN_NAME}. Refreshes every {REFRESH_INTERVAL} s.")
print("Close the window to stop the animation.")
plt.show()

