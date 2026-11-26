"""Downloads daily prices for the traded symbols and the benchmarks.
Usage: python src/fetch_market_data.py
Output: data/external/prices.csv (Date x Ticker, adjusted close)
"""
import pandas as pd
import yfinance as yf

trades = pd.read_csv("data/processed/trades.csv")
symbols = sorted(trades["symbol"].unique())
benchmarks = ["SPY", "QQQ", "^VIX", "USDTRY=X"]
tickers = symbols + [b for b in benchmarks if b not in symbols]

prices = yf.download(tickers, start="2026-03-01", auto_adjust=True, progress=False)["Close"]
prices.to_csv("data/external/prices.csv")
print(f"{len(tickers)} symbols, {len(prices)} days -> data/external/prices.csv")
