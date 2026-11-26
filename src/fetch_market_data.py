"""İşlem yapılan semboller + benchmark'lar için günlük fiyatları indirir.
Kullanım: python src/fetch_market_data.py
Çıktı: data/external/prices.csv (Date x Ticker, düzeltilmiş kapanış)
"""
import pandas as pd
import yfinance as yf

trades = pd.read_csv("data/processed/trades.csv")
symbols = sorted(trades["symbol"].unique())
benchmarks = ["SPY", "QQQ", "^VIX", "USDTRY=X"]
tickers = symbols + [b for b in benchmarks if b not in symbols]

prices = yf.download(tickers, start="2026-03-01", auto_adjust=True, progress=False)["Close"]
prices.to_csv("data/external/prices.csv")
print(f"{len(tickers)} sembol, {len(prices)} gün -> data/external/prices.csv")
