💰 Crypto Tracker

A Python-based Crypto Tracker that fetches real-time cryptocurrency data using a public API and displays key market information such as current price, market capitalization, and 24-hour price change. This project demonstrates API integration, JSON data handling, and basic data visualization.

🚀 Features

Fetch real-time cryptocurrency prices

Display market cap and 24-hour change

Track multiple cryptocurrencies

Simple and user-friendly interface

Optional data visualization using Matplotlib

🧠 Technologies Used

Python

Requests

JSON

Pandas (optional)

Matplotlib (for visualization, if included)

📂 Project Structure
Crypto-Tracker/
│
├── main.py          # Main script
├── crypto_data.csv  # Saved price data (optional)
├── README.md        # Project documentation
└── requirements.txt # Required libraries

⚙️ How It Works

The user selects or enters a cryptocurrency name (e.g., Bitcoin, Ethereum).

The program sends a request to a crypto API (such as CoinGecko or CoinMarketCap).

The API returns data in JSON format.

The script extracts relevant details like price and percentage change.

Data is displayed on the screen and optionally saved to a CSV file.

▶️ Installation & Setup

Clone the repository:

git clone https://github.com/your-username/crypto-tracker.git


Navigate to the project folder:

cd crypto-tracker


Install required libraries:

pip install -r requirements.txt


Run the program:

python main.py

🎯 Objective

The goal of this project is to understand how real-time financial data can be fetched and processed using APIs, while learning practical Python skills in data handling and visualization.
