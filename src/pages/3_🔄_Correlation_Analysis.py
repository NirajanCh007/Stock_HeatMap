import streamlit as st
import plotly.express as px
from utils.data import DEFAULT_TICKERS, calculate_correlation_matrix

st.set_page_config(page_title="Correlation Analysis", layout="wide")

st.title("🔄 Stock Correlation Analysis")

# Sidebar controls
st.sidebar.header("Settings")
selected_tickers = st.sidebar.multiselect(
    "Select Stocks",
    DEFAULT_TICKERS,
    default=DEFAULT_TICKERS[:6]
)

timeframe = st.sidebar.selectbox(
    "Timeframe",
    ["1mo", "3mo", "6mo", "1y", "2y", "5y"],
    index=2
)

if len(selected_tickers) < 2:
    st.warning("Please select at least 2 stocks to analyze correlations.")
else:
    # Calculate correlation matrix
    corr_matrix = calculate_correlation_matrix(selected_tickers, period=timeframe)
    
    # Create heatmap
    fig = px.imshow(
        corr_matrix,
        labels=dict(color="Correlation"),
        color_continuous_scale="RdBu",
        aspect="auto",
        title=f"Stock Price Correlation Matrix ({timeframe})"
    )
    
    # Update layout
    fig.update_layout(
        width=800,
        height=800,
    )
    
    # Display correlation heatmap
    st.plotly_chart(fig, use_container_width=True)
    
    # Display correlation matrix as table
    st.subheader("Correlation Matrix")
    st.dataframe(corr_matrix.round(3), use_container_width=True)
    
    # Insights
    st.subheader("Key Insights")
    
    # Find highest correlation pair
    corr_pairs = []
    for i in range(len(corr_matrix.index)):
        for j in range(i+1, len(corr_matrix.columns)):
            corr_pairs.append({
                'Stock1': corr_matrix.index[i],
                'Stock2': corr_matrix.columns[j],
                'Correlation': corr_matrix.iloc[i,j]
            })
    
    if corr_pairs:
        highest_corr = max(corr_pairs, key=lambda x: abs(x['Correlation']))
        lowest_corr = min(corr_pairs, key=lambda x: abs(x['Correlation']))
        
        st.write(f"🔹 Strongest correlation: **{highest_corr['Stock1']}** and **{highest_corr['Stock2']}** "
                f"(correlation: {highest_corr['Correlation']:.3f})")
        
        st.write(f"🔹 Weakest correlation: **{lowest_corr['Stock1']}** and **{lowest_corr['Stock2']}** "
                f"(correlation: {lowest_corr['Correlation']:.3f})")
        
        # Diversification suggestions
        if highest_corr['Correlation'] > 0.7:
            st.warning("⚠️ High correlation detected! Consider diversifying your portfolio to reduce risk.")