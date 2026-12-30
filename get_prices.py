import yfinance as yf

# stocks, bonds, gold, oil, euro
tickers = ["SPY", "TLT", "GLD", "USO", "FXE"]

# daily prices, adjusted for dividends
daily = yf.download(tickers, start="2007-01-01", end="2026-12-01", auto_adjust=True)["Close"]

# keep only the last price of each month
monthly = daily.resample("ME").last()

monthly.to_csv("prices.csv")
print(monthly.tail())
print("Months:", len(monthly))
