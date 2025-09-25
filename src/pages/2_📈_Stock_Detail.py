import streamlit as st
import plotly.graph_objects as go
from datetime import datetime, timedelta
from utils.data import DEFAULT_TICKERS, fetch_stock_data
import pandas as pd
import ta

st.set_page_config(page_title="Stock Detail", layout="wide")

st.title("📈 Stock Detail Analysis")

# Sidebar controls
selected_ticker = st.sidebar.selectbox("Select Stock", DEFAULT_TICKERS)
timeframe = st.sidebar.selectbox(
    "Timeframe",
    ["1mo", "3mo", "6mo", "1y", "2y", "5y"],
    index=2
)

# Technical indicators
show_sma = st.sidebar.checkbox("Show SMA", True)
show_rsi = st.sidebar.checkbox("Show RSI", True)
show_macd = st.sidebar.checkbox("Show MACD", True)

# Fetch data
df = fetch_stock_data([selected_ticker], period=timeframe)

# If multiple tickers were fetched, get the specific ticker data
if len(DEFAULT_TICKERS) > 1:
    ohlcv = pd.DataFrame({
        'Open': df[selected_ticker]['Open'],
        'High': df[selected_ticker]['High'],
        'Low': df[selected_ticker]['Low'],
        'Close': df[selected_ticker]['Close'],
        'Volume': df[selected_ticker]['Volume']
    })
else:
    ohlcv = df

# Calculate technical indicators
if show_sma:
    ohlcv['SMA20'] = ta.trend.sma_indicator(ohlcv['Close'], window=20)
    ohlcv['SMA50'] = ta.trend.sma_indicator(ohlcv['Close'], window=50)

if show_rsi:
    ohlcv['RSI'] = ta.momentum.rsi(ohlcv['Close'], window=14)

if show_macd:
    macd = ta.trend.MACD(ohlcv['Close'])
    ohlcv['MACD'] = macd.macd()
    ohlcv['MACD_Signal'] = macd.macd_signal()
    ohlcv['MACD_Hist'] = macd.macd_diff()

# Create candlestick chart
fig = go.Figure()

fig.add_trace(
    go.Candlestick(
        x=ohlcv.index,
        open=ohlcv['Open'],
        high=ohlcv['High'],
        low=ohlcv['Low'],
        close=ohlcv['Close'],
        name=selected_ticker
    )
)

if show_sma:
    fig.add_trace(go.Scatter(x=ohlcv.index, y=ohlcv['SMA20'], name='SMA20', line=dict(color='orange')))
    fig.add_trace(go.Scatter(x=ohlcv.index, y=ohlcv['SMA50'], name='SMA50', line=dict(color='blue')))

fig.update_layout(
    title=f'{selected_ticker} Price Chart',
    yaxis_title='Price',
    xaxis_title='Date',
    height=600
)

# Display main chart
st.plotly_chart(fig, use_container_width=True)

# Display RSI if selected
if show_rsi:
    rsi_fig = go.Figure()
    rsi_fig.add_trace(go.Scatter(x=ohlcv.index, y=ohlcv['RSI'], name='RSI'))
    rsi_fig.add_hline(y=70, line_color='red', line_dash='dash')
    rsi_fig.add_hline(y=30, line_color='green', line_dash='dash')
    rsi_fig.update_layout(
        title='Relative Strength Index (RSI)',
        yaxis_title='RSI',
        height=300
    )
    st.plotly_chart(rsi_fig, use_container_width=True)

# Display MACD if selected
if show_macd:
    macd_fig = go.Figure()
    macd_fig.add_trace(go.Scatter(x=ohlcv.index, y=ohlcv['MACD'], name='MACD'))
    macd_fig.add_trace(go.Scatter(x=ohlcv.index, y=ohlcv['MACD_Signal'], name='Signal'))
    macd_fig.add_trace(go.Bar(x=ohlcv.index, y=ohlcv['MACD_Hist'], name='Histogram'))
    macd_fig.update_layout(
        title='MACD',
        yaxis_title='MACD',
        height=300
    )
    st.plotly_chart(macd_fig, use_container_width=True)

# Display summary statistics
st.subheader("Summary Statistics")
latest_price = ohlcv['Close'].iloc[-1]
price_change = ((latest_price / ohlcv['Close'].iloc[0]) - 1) * 100
volume = ohlcv['Volume'].iloc[-1]

col1, col2, col3 = st.columns(3)
col1.metric("Latest Price", f"${latest_price:.2f}", f"{price_change:.2f}%")
col2.metric("Volume", f"{volume:,.0f}")
col3.metric("Period", timeframe)