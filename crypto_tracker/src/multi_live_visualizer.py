# src/multi_live_visualizer.py
"""
Live Cryptocurrency Bar Chart
-----------------------------
Displays the most recent price of multiple coins as a live-updating bar chart.
"""

import os
import re
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# === Backend setup ===
os.environ["MPLBACKEND"] = "TkAgg"
try:
    matplotlib.use("TkAgg")  # GUI backend (popup)
except Exception:
    matplotlib.use("Agg")    # fallback (saves image only)

# === Settings ===
CSV_FILE = "data/crypto_data.csv"
COINS_TO_TRACK = ["BTC", "ETH", "SOL"]   # 👈 change coins as needed
REFRESH_INTERVAL = 10                    # seconds between updates
# =================

def extract_numeric_price(value: str) -> float:
    """Extract the first numeric value from messy text like '$62,000\\nBTC'."""
    if not isinstance(value, str):
        return 0.0
    clean = re.findall(r"\d+(?:\.\d+)?", value.replace(",", ""))
    return float(clean[0]) if clean else 0.0


def load_latest_prices() -> pd.DataFrame:
    """Read the CSV and return only the latest price per coin."""
    if not os.path.exists(CSV_FILE):
        print(f"❌ CSV file not found: {CSV_FILE}")
        return pd.DataFrame()

    df = pd.read_csv(CSV_FILE)
    if not {"Name", "Price", "Timestamp"}.issubset(df.columns):
        print("❌ CSV missing required columns: Name, Price, Timestamp")
        return pd.DataFrame()

    # Clean numeric price + timestamps
    df["Numeric Price"] = df["Price"].apply(extract_numeric_price)
    df["Timestamp"] = pd.to_datetime(df["Timestamp"], errors="coerce")

    # Keep only the most recent entry per coin
    latest = (
        df.sort_values("Timestamp")
        .groupby("Name", as_index=False)
        .last()
    )
    return latest


# === Figure setup ===
fig, ax = plt.subplots(figsize=(8, 5))
plt.title("Live Cryptocurrency Prices (Bar Chart)")
plt.ylabel("Price (USD)")
plt.grid(axis="y", linestyle="--", alpha=0.5)


def update(frame):
    """Refresh the bar chart each cycle."""
    ax.clear()
    ax.set_title("Live Cryptocurrency Prices", fontsize=14)
    ax.set_ylabel("Price (USD)")
    ax.grid(axis="y", linestyle="--", alpha=0.4)

    data = load_latest_prices()
    if data.empty:
        ax.text(0.5, 0.5, "No data available yet", ha="center", va="center", fontsize=12)
        return

    labels, values = [], []
    for coin in COINS_TO_TRACK:
        row = data[data["Name"].str.contains(coin, case=False, na=False)]
        if not row.empty:
            labels.append(coin)
            values.append(float(row["Numeric Price"].iloc[0]))

    if not values:
        ax.text(0.5, 0.5, "Selected coins not found in CSV", ha="center", va="center")
        return

    # Draw bars
    bars = ax.bar(labels, values, color=["#3498db", "#2ecc71", "#e67e22", "#9b59b6"])
    for bar, val in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width() / 2, val, f"${val:,.2f}",
                ha="center", va="bottom", fontsize=9)

    plt.tight_layout()
    os.makedirs("data", exist_ok=True)
    plt.savefig("data/live_bar_chart.png")
    print("✅ Chart updated and saved at data/live_bar_chart.png")


# === Animation setup ===
ani = FuncAnimation(
    fig,
    update,
    interval=REFRESH_INTERVAL * 1000,
    cache_frame_data=False  # prevents frame caching warning
)

print(f"🚀 Live bar chart started for {', '.join(COINS_TO_TRACK)} (updates every {REFRESH_INTERVAL}s)")
print("Close the window to stop.")
plt.show()
