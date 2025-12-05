# src/main.py
import time
import schedule
from scraper import scrape_top_10_cryptos
from data_handler import save_to_csv, filter_by_price, filter_by_change


def job():
    """This function runs every time the scheduler triggers."""
    print("\n============================")
    print("🔁 Running scheduled crypto scrape...")
    df = scrape_top_10_cryptos(headless=True)

    print("\n--- Full Data ---")
    print(df)

    # Example filters (you can change the numbers!)
    filtered_by_price = filter_by_price(df, min_price=20000)
    print("\n--- Coins above $20,000 ---")
    print(filtered_by_price)

    filtered_by_change = filter_by_change(df, min_change=0)
    print("\n--- Positive 24h Change ---")
    print(filtered_by_change)

    save_to_csv(df)
    print("✅ Scrape complete and saved.")


def main():
    """Set up the schedule to run every 10 minutes."""
    print("🚀 Crypto Price Tracker started")
    job()  # run immediately once

    # Schedule it to run every 10 minutes
    schedule.every(2).minutes.do(job)

    # Keep running forever
    while True:
        schedule.run_pending()
        time.sleep(1)


if __name__ == "__main__":
    main()
from visualizer import plot_price_trend

# At the end of main()
plot_price_trend("data/crypto_data.csv", coin_name="Bitcoin")
