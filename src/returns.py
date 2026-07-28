import pandas as pd

def get_returns(prices):
    return prices.pct_change().dropna()
if __name__ == "__main__":
    from src.data import get_prices
    prices = get_prices()
    returns = get_returns(prices)
    print(returns.head())