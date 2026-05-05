def simple_backtest(df):
    df = df.copy()
    df["Signal"] = df["SMA20"] > df["SMA50"]
    df["Position"] = df["Signal"].shift(1)
    df["Strategy Return"] = df["Position"] * df["Return"]

    return df["Strategy Return"].cumsum().iloc[-1]