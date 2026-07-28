# DEVLOG - monte-carlo-var

## 2026-07-27

### What I worked on:
Today I built a Monte Carlo Value at Risk engine in Python. I split the project into four files, one for pulling price data, one for computing returns, one for running the simulation, and one for calculating the VaR number and plotting it. I also wrote a main.py to run the whole thing start to finish.

The way it works is I pull 5 years of real stock prices, compute how much each stock moved day to day, then run 100,000 simulated trading days using random returns that are correlated the same way the real stocks are. At the end I sort all the results and find the cutoff where the worst 5% of days start. That number is the VaR.

### What I struggled with:
I got a ModuleNotFoundError because Python was looking for config.py in the wrong folder. The fix was running files with the -m flag from the root directory instead of running them directly.

In simulation.py I named the Cholesky result chol_matrix but accidentally typed L inside the loop so Python had no idea what L was. I also forgot to create a list before the loop so I was only keeping the last result instead of all 100,000.

### Decisions I made:
I passed the prices dataframe into get_returns() as a parameter instead of reading the CSV inside the function. That way each function just takes an input and returns an output and nothing is hidden.

I used the covariance matrix instead of a correlation matrix because covariance captures both how related the stocks are and how volatile each one is. Using correlation alone would have made the risk look smaller than it actually is.

### What to do next:
Next I am going to turn this into a full web app with a React frontend and a FastAPI backend so any user can type in their own stocks and get results. I am also going to add two more VaR methods and a portfolio optimizer.