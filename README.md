# Stock Market Heatmap & Analysis

A comprehensive stock market analysis tool that provides:

- **Market Heatmaps**: Visualize stock performance across the market
- **Correlation Analysis**: See how stocks move together
- **Technical Analysis**: View candlestick charts with technical indicators
- **Sector Analysis**: Track sector-wise performance

## Features

- Daily performance heatmaps
- Stock correlation analysis
- Interactive candlestick charts
- Sector-wise insights
- Custom stock watchlists

## Setup

1. Clone the repository
```bash
git clone https://github.com/yourusername/stock-heatmap.git
cd stock-heatmap
```

2. Create and activate virtual environment
```bash
python -m venv .venv
# Windows
.\.venv\Scripts\activate
# Linux/macOS
source .venv/bin/activate
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

## Usage

1. Run the main script (generates static heatmap):
```bash
python src/main.py --tickers AAPL MSFT GOOG TSLA AMZN NVDA
```

2. Run the interactive Streamlit app:
```bash
streamlit run src/streamlit_app.py
```

## Project Structure

```
stock-heatmap/
├─ src/
│  ├─ main.py           # Static heatmap generator
│  ├─ streamlit_app.py  # Interactive web app
│  └─ utils/            # Utility functions
├─ outputs/             # Generated visualizations
├─ requirements.txt     # Project dependencies
└─ README.md           # This file
```

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.