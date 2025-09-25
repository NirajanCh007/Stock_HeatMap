import streamlit as st
import yfinance as yf
import pandas as pd
from utils.data import DEFAULT_TICKERS

st.set_page_config(
    page_title="Stock Market Analysis",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Stock Market Analysis Dashboard")
st.sidebar.success("Select a page above.")

st.markdown(
    """
    ### Welcome to the Stock Market Analysis Dashboard! 📈
    
    This application provides comprehensive tools for analyzing stock market data:
    
    * 🌍 **Market Heatmap**: Visualize market performance with an interactive treemap
    * 📈 **Stock Detail**: Analyze individual stocks with technical indicators
    * 🔄 **Correlation Analysis**: Understand relationships between different stocks
    
    Navigate using the sidebar to explore different features.
    
    #### Getting Started
    1. Visit the **Market Heatmap** to see overall market performance
    2. Use **Stock Detail** to analyze specific stocks with technical indicators
    3. Check **Correlation Analysis** to understand stock relationships
    
    Data is sourced from Yahoo Finance and updated regularly.
    """
)

# Quick Market Overview
st.subheader("Quick Market Overview")
col1, col2 = st.columns(2)

with col1:
    st.write("Top Gainers Today")
    try:
        daily_returns = pd.DataFrame()
        for ticker in DEFAULT_TICKERS[:5]:  # Limit to 5 stocks for quick overview
            data = yf.download(ticker, period="2d")['Close']
            returns = ((data.iloc[-1] / data.iloc[0]) - 1) * 100
            daily_returns.loc[ticker, 'Return'] = returns
        
        daily_returns = daily_returns.sort_values('Return', ascending=False)
        daily_returns['Return'] = daily_returns['Return'].round(2).astype(str) + '%'
        st.dataframe(daily_returns.head(), use_container_width=True)
    except Exception as e:
        st.error(f"Error fetching market data: {str(e)}")

with col2:
    st.write("Market Stats")
    indices = {
        '^GSPC': 'S&P 500',
        '^DJI': 'Dow Jones',
        '^IXIC': 'NASDAQ'
    }
    
    try:
        for ticker, name in indices.items():
            data = yf.download(ticker, period="2d")['Close']
            change = ((data.iloc[-1] / data.iloc[0]) - 1) * 100
            st.metric(
                name,
                f"${data.iloc[-1]:,.2f}",
                f"{change:+.2f}%"
            )
    except Exception as e:
        st.error(f"Error fetching index data: {str(e)}")