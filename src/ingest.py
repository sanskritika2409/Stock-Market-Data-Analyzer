import yfinance as yf
import pandas as pd

def fetch_data(ticker, start="2022-01-01", end=None):
    df = yf.download(ticker, start=start, end=end)
    df.reset_index(inplace=True)
    return df

if __name__ == "__main__":
    data = fetch_data("AAPL")
    print(data.head())