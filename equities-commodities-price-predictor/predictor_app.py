import streamlit as st
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
import matplotlib.pyplot as plt

st.set_page_config(page_title="Price Predictor", page_icon="📈", layout="centered")
st.title("📈 Equities & Commodities Price Predictor (Jun–Sep 2025)")

st.write("Upload a CSV with columns: symbol,date,close. We'll build lag features and train a simple regression model.")

uploaded = st.file_uploader("CSV file", type=["csv"])
if uploaded is None:
    st.info("Using sample data from data/sample_prices.csv.")
    df = pd.read_csv("data/sample_prices.csv")
else:
    df = pd.read_csv(uploaded)

# Normalize columns
df.columns = [c.strip().lower() for c in df.columns]
df['date'] = pd.to_datetime(df['date'])
df = df.sort_values(['symbol','date'])

symbols = df['symbol'].unique().tolist()
sym = st.selectbox("Symbol", symbols)

horizon = st.slider("Forecast horizon (days)", 1, 10, 3)

work = df[df['symbol']==sym].copy()
work['close'] = pd.to_numeric(work['close'], errors='coerce')
work = work.dropna(subset=['close'])

# Feature engineering
for lag in [1,2,3,5,10]:
    work[f'lag_{lag}'] = work['close'].shift(lag)
work['roll_3'] = work['close'].rolling(3).mean()
work['roll_5'] = work['close'].rolling(5).mean()
work = work.dropna()

X = work[[c for c in work.columns if c.startswith('lag_') or c.startswith('roll_')]].values
y = work['close'].values

if len(work) < 20:
    st.warning("Not enough data after feature creation. Add more rows.")
else:
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, shuffle=False)
    model = LinearRegression()
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    mae = mean_absolute_error(y_test, y_pred)

    st.write(f"MAE on holdout: **{mae:.3f}**")    

    # Last known features for iterative forecasting
    last = work.iloc[-1:].copy()
    preds = []
    dates = []
    last_date = work['date'].max()
    future_date = last_date
    feats_cols = [c for c in work.columns if c.startswith('lag_') or c.startswith('roll_')]

    history = work[['date','close']].copy()

    # Build iterative forecast using predicted close as next lag_1
    lag_values = [last[f'lag_{k}'].values[0] for k in [1,2,3,5,10]]
    roll3 = last['roll_3'].values[0]
    roll5 = last['roll_5'].values[0]

    for step in range(horizon):
        future_date = future_date + pd.Timedelta(days=1)
        # Simple heuristic: next value predicted from current lags/rolls
        feat_vec = np.array(lag_values + [roll3, roll5]).reshape(1,-1)
        next_close = float(model.predict(feat_vec)[0])
        preds.append(next_close)
        dates.append(future_date)

        # Update lags/rolls
        lag_values = [next_close] + lag_values[:-1]  # shift
        roll3 = (roll3*3 - lag_values[2] + next_close)/3 if step>0 else roll3
        roll5 = (roll5*5 - (lag_values[4] if len(lag_values)>=5 else lag_values[-1]) + next_close)/5 if step>0 else roll5

    # Plot history and forecast
    fig = plt.figure()
    plt.plot(history['date'], history['close'], label='History')
    plt.plot(dates, preds, label='Forecast')
    plt.xlabel('Date'); plt.ylabel('Price'); plt.title(f'{sym} — {horizon}-day Forecast')
    plt.legend()
    st.pyplot(fig)
