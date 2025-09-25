# src/main.py
import argparse
from datetime import date
import os

import yfinance as yf
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def fetch_adj_close(tickers, start, end):
    df = yf.download(tickers, start=start, end=end, progress=False)
    # Get Close prices if Adj Close is not available
    col = 'Adj Close' if 'Adj Close' in df.columns else 'Close'
    df = df[col]
    # When only one ticker, yfinance returns a Series, convert to DataFrame
    if isinstance(df, pd.Series):
        df = df.to_frame(tickers[0])
    return df

def compute_returns_and_corr(df):
    returns = df.pct_change().dropna()
    corr = returns.corr()
    return returns, corr

def plot_corr_heatmap(corr, outpath="outputs/heatmap.png"):
    os.makedirs(os.path.dirname(outpath) or ".", exist_ok=True)
    plt.figure(figsize=(10, 8))
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", center=0, linewidths=0.5)
    plt.title("Stock Correlation Heatmap")
    plt.tight_layout()
    plt.savefig(outpath, dpi=150)
    print(f"Heatmap saved to {outpath} - main.py:33")
    plt.show()

def main():
    p = argparse.ArgumentParser(description="Create stock correlation heatmap")
    p.add_argument("--tickers", nargs="+", default=["AAPL","MSFT","GOOG","TSLA","AMZN","NVDA"],
                   help="Space-separated list of tickers, e.g. --tickers AAPL MSFT")
    p.add_argument("--start", default="2024-01-01", help="Start date YYYY-MM-DD")
    p.add_argument("--end", default=str(date.today()), help="End date YYYY-MM-DD")
    p.add_argument("--out", default="outputs/heatmap.png", help="Output image path")
    args = p.parse_args()

    print("Fetching data for: - main.py:45", args.tickers)
    df = fetch_adj_close(args.tickers, args.start, args.end)
    returns, corr = compute_returns_and_corr(df)
    print("Correlation matrix:\n - main.py:48", corr.round(3))
    plot_corr_heatmap(corr, args.out)

if __name__ == "__main__":
    main()