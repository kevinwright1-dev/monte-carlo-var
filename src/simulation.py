from config import NUM_SIMULATIONS, WEIGHTS, PORTFOLIO_VALUE
import numpy as np


def run_simulation(returns):
    cov_matrix = np.cov(returns, rowvar=False)
    chol_matrix = np.linalg.cholesky(cov_matrix)
    mean_returns = returns.mean(axis=0)
    pnl_list = []
    for _ in range(NUM_SIMULATIONS):
        z = np.random.standard_normal(3)
        daily_returns = mean_returns + chol_matrix @ z
        pnl = PORTFOLIO_VALUE * np.dot(WEIGHTS, daily_returns)
        pnl_list.append(pnl)
    return pnl_list

if __name__ == "__main__":
    from src.data import get_prices
    from src.returns import get_returns
    prices = get_prices()
    returns = get_returns(prices)
    pnl_list = run_simulation(returns)
    print(f"Simulations run: {len(pnl_list)}")
    print(f"Sample pnl values: {pnl_list[:5]}")