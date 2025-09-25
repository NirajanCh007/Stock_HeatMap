import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
import streamlit as st

# List of S&P 500 top tech companies (example subset)
DEFAULT_TICKERS = [
    'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA', 'META', 'TSLA', 'AVGO', 
    'ORCL', 'CSCO', 'CRM', 'ACN', 'ADBE', 'AMD'
]

# Sector mapping (example)
SECTOR_MAPPING = {
    'AAPL': 'Technology', 'MSFT': 'Technology', 'GOOGL': 'Technology',
    'AMZN': 'Consumer Cyclical', 'NVDA': 'Technology', 'META': 'Technology',
    'TSLA': 'Consumer Cyclical', 'AVGO': 'Technology', 'ORCL': 'Technology',
    'CSCO': 'Technology', 'CRM': 'Technology', 'ACN': 'Technology',
    'ADBE': 'Technology', 'AMD': 'Technology'
}

@st.cache_data
def fetch_stock_data(tickers, period='1y'):
    """Fetch stock data for multiple tickers."""
    df = yf.download(tickers, period=period, group_by='ticker', progress=False)
    
    # If single ticker, restructure the dataframe
    if len(tickers) == 1:
        df.columns = pd.MultiIndex.from_product([tickers, df.columns])
    
    return df

@st.cache_data
def get_daily_returns(tickers, lookback_days=1):
    """Calculate daily returns for multiple stocks."""
    end_date = datetime.now()
    start_date = end_date - timedelta(days=lookback_days + 1)
    
    df = fetch_stock_data(tickers, period=f"{lookback_days + 1}d")
    
    returns_dict = {}
    market_caps = {}
    
    for ticker in tickers:
        try:
            # Get closing prices
            if len(tickers) > 1:
                closes = df[ticker]['Close']
            else:
                closes = df['Close']
            
            # Calculate return
            returns_dict[ticker] = ((closes.iloc[-1] / closes.iloc[0]) - 1) * 100
            
            # Get market cap
            stock = yf.Ticker(ticker)
            market_caps[ticker] = stock.info.get('marketCap', 0)
        except Exception as e:
            print(f"Error processing {ticker}: {str(e)}")
            returns_dict[ticker] = 0
            market_caps[ticker] = 0
    
    return pd.DataFrame({
        'Ticker': list(returns_dict.keys()),
        'Return': list(returns_dict.values()),
        'MarketCap': list(market_caps.values()),
        'Sector': [SECTOR_MAPPING.get(t, 'Other') for t in returns_dict.keys()]
    })

@st.cache_data
def calculate_correlation_matrix(tickers, period='1y'):
    """Calculate correlation matrix for selected stocks."""
    df = fetch_stock_data(tickers, period=period)
    
    # Calculate daily returns for correlation
    returns_dict = {}
    for ticker in tickers:
        if len(tickers) > 1:
            closes = df[ticker]['Close']
        else:
            closes = df['Close']
        returns_dict[ticker] = closes.pct_change()
    
    returns_df = pd.DataFrame(returns_dict)
    return returns_df.corr()