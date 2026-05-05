import streamlit as st
import pandas as pd
import yfinance as yf
import plotly.graph_objects as go
import numpy as np

st.set_page_config(page_title="Stock Analyzer", layout="wide")

st.title("📊 Stock Market Data Analyzer")

ticker = st.text_input("Enter Stock Ticker", "AAPL")
start = st.date_input("Start Date", pd.to_datetime("2022-01-01"))
end = st.date_input("End Date", pd.to_datetime("today"))

@st.cache_data
def load_data(ticker, start, end):
    df = yf.download(ticker, start=start, end=end)
    df.reset_index(inplace=True)
    return df

df = load_data(ticker, start, end)
df.columns = [col[0] if isinstance(col, tuple) else col for col in df.columns]

# Indicators
df["SMA20"] = df["Close"].rolling(20).mean()
df["SMA50"] = df["Close"].rolling(50).mean()
df["Return"] = df["Close"].pct_change()

volatility = df["Return"].std() * np.sqrt(252)

# Metrics
col1, col2, col3 = st.columns(3)

last_price = float(df["Close"].iloc[-1])
first_price = float(df["Close"].iloc[0])

col1.metric("Price", f"{last_price:.2f}")
col2.metric("Volatility", f"{volatility:.2f}")
col3.metric("Total Return %", f"{((last_price/first_price)-1)*100:.2f}%")
col2.metric("Volatility", f"{volatility:.2f}")
col3.metric("Total Return %", f"{((df['Close'].iloc[-1]/df['Close'].iloc[0])-1)*100:.2f}%")

# Chart
fig = go.Figure()
fig.add_trace(go.Scatter(x=df["Date"], y=df["Close"], name="Close"))
fig.add_trace(go.Scatter(x=df["Date"], y=df["SMA20"], name="SMA20"))
fig.add_trace(go.Scatter(x=df["Date"], y=df["SMA50"], name="SMA50"))

st.plotly_chart(fig, use_container_width=True)

st.dataframe(df.tail(20))