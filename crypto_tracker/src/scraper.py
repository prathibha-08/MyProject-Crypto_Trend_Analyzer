# src/scraper.py
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd


def get_driver(headless: bool = True):
    """Initialize Chrome WebDriver."""
    options = Options()
    if headless:
        options.add_argument("--headless=new")
        options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    return driver


def scrape_top_10_cryptos(headless: bool = True) -> pd.DataFrame:
    """Scrape top 10 cryptocurrencies from CoinMarketCap using explicit waits."""
    driver = get_driver(headless=headless)
    url = "https://coinmarketcap.com/"
    driver.get(url)

    # ✅ Wait until the table of coins appears
    try:
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.XPATH, '//table//tbody/tr'))
        )
    except Exception as e:
        driver.quit()
        raise RuntimeError("Page took too long to load or structure changed!") from e

    rows = driver.find_elements(By.XPATH, '//table//tbody/tr')[:10]
    data = []

    for row in rows:
        try:
            name = row.find_element(By.XPATH, './/p[contains(@class,"coin-item-symbol")]/..').text.split("\n")[0]
        except Exception:
            try:
                name = row.find_element(By.XPATH, './/p[contains(@class,"sc-1eb5slv-0")]').text
            except Exception:
                name = "N/A"

        try:
            price = row.find_element(By.XPATH, './/a[contains(@href,"/currencies/")]/div').text
        except Exception:
            try:
                price = row.find_element(By.XPATH, './/td[3]').text
            except Exception:
                price = "N/A"

        try:
            change_24h = row.find_element(By.XPATH, './/td[5]').text
        except Exception:
            change_24h = "N/A"

        try:
            market_cap = row.find_element(By.XPATH, './/td[7]').text
        except Exception:
            market_cap = "N/A"

        data.append({
            "Name": name,
            "Price": price,
            "24h Change": change_24h,
            "Market Cap": market_cap
        })

    driver.quit()
    return pd.DataFrame(data)


if __name__ == "__main__":
    df = scrape_top_10_cryptos(headless=False)
    print(df)
