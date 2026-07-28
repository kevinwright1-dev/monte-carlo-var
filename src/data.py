from config import TICKERS, START_DATE, END_DATE, PRICES_PATH
import yfinance as yf


def get_prices():
    data = yf.download(TICKERS, start=START_DATE, end=END_DATE)
    data["Close"].to_csv(PRICES_PATH)
    return data["Close"]
    
if __name__ == "__main__":
    prices = get_prices()
    print(prices.head())