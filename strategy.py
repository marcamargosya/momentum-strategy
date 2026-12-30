import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

COST = 0.001  # 0.1% paid on every amount traded


def signals(prices):
    """+1 (buy) if the price is above its level 12 months ago, -1 (sell) if below."""
    return np.sign(prices / prices.shift(12) - 1)


def backtest(prices, cost=COST):
    """Monthly profit of the strategy, splitting the money equally between markets."""
    monthly_returns = prices / prices.shift(1) - 1
    # use LAST month's signal for this month, so we never look into the future
    positions = signals(prices).shift(1)
    traded = positions.fillna(0).diff().abs()
    profit = positions * monthly_returns - cost * traded
    return profit[positions.notna().all(axis=1)].mean(axis=1)


def sharpe(returns):
    """Average return divided by its risk, per year (cash interest ignored)."""
    return returns.mean() / returns.std() * np.sqrt(12)


def max_drawdown(returns):
    """Worst fall from a peak."""
    wealth = np.concatenate([[1.0], (1 + returns).cumprod()])
    return (wealth / np.maximum.accumulate(wealth) - 1).min()


def report(name, returns):
    yearly = (1 + returns).prod() ** (12 / len(returns)) - 1
    print(f"{name:15} return {yearly:6.1%} a year | Sharpe {sharpe(returns):5.2f} | "
          f"worst fall {max_drawdown(returns):6.1%}")


if __name__ == "__main__":
    prices = pd.read_csv("prices.csv", index_col=0, parse_dates=True).dropna()
    momentum = backtest(prices)
    hold = (prices / prices.shift(1) - 1).mean(axis=1).loc[momentum.index]

    print(f"{momentum.index[0]:%b %Y} to {momentum.index[-1]:%b %Y}, {len(momentum)} months")
    report("Momentum", momentum)
    report("Buy and hold", hold)

    half = len(momentum) // 2
    print("\nDoes it work in both halves?")
    report("First half", momentum.iloc[:half])
    report("Second half", momentum.iloc[half:])

    ((1 + momentum).cumprod()).plot(label="Momentum")
    ((1 + hold).cumprod()).plot(label="Buy and hold")
    plt.ylabel("Value of $1")
    plt.legend()
    plt.savefig("results.png", dpi=150)
