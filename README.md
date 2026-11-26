# Trading Behavior Analysis: A Data-Driven Look at My Own Investing Behavior

> **DSA 210 Term Project** · Sabancı University

## Motivation
Since April 2026 I have been trading US stocks and ETFs through Midas. This project does not ask "which stock is good?" but **"what kind of investor am I?"**: viewed through data, are my decisions rational, or do I fall into the mistakes described by behavioral finance?

## Data
| Source | Contents | Period |
|---|---|---|
| Midas monthly account statements (personal) | 98 orders, 41 cash/FX transactions, monthly portfolio snapshots, positions, dividends | Apr–Oct 2026 |
| Yahoo Finance (`yfinance`) | Daily prices of the symbols I traded, SPY/QQQ benchmarks, VIX, USD/TRY | Mar 2026 – |

The raw PDFs are **not** in the repo because they contain personal information. `src/parse_midas.py` converts these PDFs into anonymized CSVs (`data/processed/`).

## Research Questions and Hypotheses
1. **Did I beat the market?** My return compared with a QQQ/SPY buy-and-hold strategy using the same cash flows.
   *H₀: The return of my active trading does not differ from the benchmark.*
2. **Disposition effect:** Do I sell winners too early and hold on to losers? (Odean, 1998 — PGR vs. PLR)
   *H₀: PGR = PLR*
3. **Overtrading:** How much do commissions and trading frequency reduce my return?
4. **Momentum chasing:** Are my purchases concentrated in periods when the stock has risen over the preceding days?
5. **Currency effect:** How different is my return in TRY terms compared with USD terms?

## Repository Structure
```
├── data/
│   ├── raw/          # raw PDFs (gitignored, never committed)
│   ├── processed/    # anonymized CSVs (trades, cash_flows, holdings, ...)
│   └── external/     # yfinance price data
├── notebooks/
│   ├── 01_eda.ipynb
│   └── 02_hypothesis_tests.ipynb
├── src/
│   ├── parse_midas.py
│   └── fetch_market_data.py
└── reports/figures/
```

## How to Run
```bash
pip install -r requirements.txt
python src/parse_midas.py data/raw data/processed   # (only if you have the statements)
python src/fetch_market_data.py
jupyter notebook notebooks/
```

## Findings
*Work in progress — will be updated as the analysis progresses.*

## Limitations
- Small sample (~90 filled trades over 7 months): results cannot be generalized; this is a personal case study.
- Portfolio values come from monthly snapshots; daily values are reconstructed from price data.

## Data Notes
The processed CSVs keep the original Turkish category labels from the Midas statements:

| Column value | Meaning |
|---|---|
| `Para Yatırma` | Deposit |
| `Para Çekme` | Withdrawal |
| `Döviz Alış` | USD purchase (TRY → USD) |
| `Döviz Satış` | USD sale (USD → TRY) |
| `Diğer Gelir` | Other income |
| `Akbank (IBAN gizlendi)` | Akbank (IBAN redacted) |
