from src.ingest import fetch_data
from src.indicators import add_indicators
from src.backtest import simple_backtest

df = fetch_data("AAPL")
df = add_indicators(df)

profit = simple_backtest(df)

print("Strategy Profit:", profit)