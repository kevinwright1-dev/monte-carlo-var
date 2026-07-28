from config import CONFIDENCE_LEVEL
import numpy as np
import matplotlib.pyplot as plt
def calculate_var(pnl_list):
    pnl_array = np.array(pnl_list)
    var = np.percentile(pnl_array, (1 - CONFIDENCE_LEVEL) * 100)
    fig, ax = plt.subplots()
    ax.hist(pnl_array, bins=50, alpha=0.7)
    ax.axvline(var, color='r', linestyle='dashed', linewidth=2)
    ax.set_title(f"Portfolio PnL Distribution with VaR at {CONFIDENCE_LEVEL*100}% Confidence Level")
    ax.set_xlabel("PnL")
    ax.set_ylabel("Frequency")
    plt.show()
    return var

if __name__ == "__main__":
    from src.data import get_prices
    from src.returns import get_returns
    from src.simulation import run_simulation
    prices = get_prices()
    returns = get_returns(prices)
    pnl_list = run_simulation(returns)
    var = calculate_var(pnl_list)
    print(f"{CONFIDENCE_LEVEL*100:.0f}% 1-day VaR: ${var:.2f}")