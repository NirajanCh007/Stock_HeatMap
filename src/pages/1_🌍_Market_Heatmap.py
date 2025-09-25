import streamlit as st
import plotly.express as px
from utils.data import DEFAULT_TICKERS, get_daily_returns

st.set_page_config(page_title="Market Heatmap", layout="wide")

st.title("📊 Market Heatmap")

# Sidebar controls
st.sidebar.header("Settings")
lookback_days = st.sidebar.slider("Lookback Period (days)", 1, 30, 1)

# Fetch data
df = get_daily_returns(DEFAULT_TICKERS, lookback_days)

# Create treemap
fig = px.treemap(
    df,
    path=[px.Constant("Market"), 'Sector', 'Ticker'],
    values='MarketCap',
    color='Return',
    color_continuous_scale='RdYlGn',
    color_continuous_midpoint=0,
    custom_data=['Return'],
    title=f'Market Performance (Last {lookback_days} days)'
)

# Update hover template
fig.update_traces(
    hovertemplate='<b>%{label}</b><br>Return: %{customdata[0]:.2f}%<extra></extra>'
)

# Update layout
fig.update_layout(
    width=1200,
    height=800,
)

# Display the heatmap
st.plotly_chart(fig, use_container_width=True)

# Display performance table
st.subheader("Performance Summary")
summary_df = df.sort_values('Return', ascending=False)
summary_df['Return'] = summary_df['Return'].round(2).astype(str) + '%'
summary_df['MarketCap'] = (summary_df['MarketCap'] / 1e9).round(2).astype(str) + 'B'
st.dataframe(summary_df, use_container_width=True)