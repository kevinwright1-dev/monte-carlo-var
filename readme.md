# monte-carlo-var

A portfolio risk engine that estimates Value at Risk (VaR) using Monte Carlo simulation on real historical market data.

## What it does

Given a portfolio of any stocks, the engine pulls historical price data, computes correlated daily returns using a covariance matrix and Cholesky decomposition, runs 100,000 simulated trading days, and outputs the 95% 1-day VaR in dollars.

## How to run

Install dependencies:

```
pip install -r requirements.txt
```

Configure your portfolio in config.py:

```python
TICKERS = ["AAPL", "MSFT", "JPM"]
WEIGHTS = [0.50, 0.30, 0.20]
PORTFOLIO_VALUE = 10000
CONFIDENCE_LEVEL = 0.95
```

Run the full pipeline:

```
python main.py
```

## Project structure

```
monte-carlo-var/
├── src/
│   ├── data.py          # pulls historical price data via yfinance
│   ├── returns.py       # computes daily percentage returns
│   ├── simulation.py    # covariance matrix, Cholesky, Monte Carlo loop
│   └── var.py           # extracts VaR from simulation results, plots histogram
├── data/
│   └── prices.csv       # cached price data
├── results/             # output charts saved here
├── main.py              # entry point
├── config.py            # portfolio settings
└── requirements.txt
```

## Key concepts

- Correlated returns are generated using Cholesky decomposition of the covariance matrix so that assets that historically move together continue to do so in simulation
- VaR is extracted as the 5th percentile of 100,000 simulated daily P&L values
- All simulation parameters are configurable via config.py

## Requirements

- Python 3.10+
- yfinance
- numpy
- pandas
- matplotlib