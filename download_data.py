import yfinance as yf
import os


def download_data(ticker, period="6mo", interval="1d"):
    os.makedirs("data", exist_ok=True)

    df = yf.download(
        ticker,
        period=period,
        interval=interval,
        auto_adjust=True
    )

    filename = f"data/{ticker.replace('.NS', '')}.csv"
    df.to_csv(filename)

    print(f"Saved to {filename}")

    return df


if __name__ == "__main__":
    download_data("RELIANCE.NS")
