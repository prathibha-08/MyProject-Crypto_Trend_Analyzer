# tests/test_scraper.py
from src.scraper import scrape_top_10_cryptos

def test_scrape_returns_dataframe():
    df = scrape_top_10_cryptos(headless=True)
    assert df is not None
    assert not df.empty
    assert "Name" in df.columns
    assert "Price" in df.columns
