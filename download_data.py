import yfinance as yf

ticker = "RELIANCE.NS"

df = yf.download(
    ticker,
    period="6mo",
    interval="1d",
    auto_adjust=True
)

df.to_csv("data/reliance.csv")

print(df.head())
print("Saved to data/reliance.csv")
