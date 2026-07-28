from src.data import get_prices
from src.returns import get_returns
from src.simulation import run_simulation
from src.var import calculate_var
if __name__ == "__main__":
    prices = get_prices()
    returns = get_returns(prices)
    pnl_list = run_simulation(returns)
    var = calculate_var(pnl_list)
    print(f"Portfolio {len(pnl_list)} simulations run")
    print(f"Sample PnL values: {pnl_list[:5]}")
    print(f"VaR: ${var:.2f}")