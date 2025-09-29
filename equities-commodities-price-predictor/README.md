# Equities & Commodities Price Predictor

**Timeline:** Jun–Sep 2025

A Streamlit app for quick price forecasting using classic ML:
- Builds lag features and rolling statistics
- Trains a simple regression model for short-horizon forecasts
- Visualizes history vs. prediction

## Usage
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
streamlit run predictor_app.py
```
Upload a CSV with columns: `symbol,date,close` (lowercase or uppercase ok). A small sample is included in `data/sample_prices.csv`.

## Notes
- This is a teaching/demo tool; not investment advice.
- Swap in your preferred models (e.g., XGBoost, Prophet) if desired.

## License
MIT
