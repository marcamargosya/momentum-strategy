import numpy as np
import pandas as pd
from strategy import backtest, max_drawdown, signals


def make(values):
    return pd.DataFrame({"A": values}, index=pd.date_range("2000-01-31", periods=len(values), freq="ME"))


def test_buys_winners_and_sells_losers():
    assert signals(make(np.arange(100, 113.0))).iloc[-1, 0] == 1
    assert signals(make(np.arange(112, 99.0, -1))).iloc[-1, 0] == -1


def test_no_looking_into_the_future():
    prices = make(100 * 1.01 ** np.arange(30))
    changed = prices.copy()
    changed.iloc[-1] = 1.0  # a crash in the last month
    assert np.allclose(backtest(prices).iloc[:-1], backtest(changed).iloc[:-1])
    assert backtest(changed).iloc[-1] < -0.9  # we held it, so we lose


def test_profit_and_cost_by_hand():
    r = backtest(make(100 * 1.01 ** np.arange(15)), cost=0.001)
    assert np.allclose(r, [0.009, 0.01])  # the first trade costs 0.1%


def test_drawdown_counts_a_loss_in_the_first_month():
    assert np.isclose(max_drawdown(pd.Series([-0.5, 0.2])), -0.5)
