# Momentum Strategy

A simple test of one question: do markets that rose over the last 12 months keep rising?

## Rule

Once a month, for each of five markets:

- if the price is above its level 12 months ago, buy
- if it is below, sell short
- hold for one month, then check again

The money is split equally between stocks (SPY), bonds (TLT), gold (GLD), oil (USO)
and the euro (FXE). Every trade costs 0.1% of the amount traded.

## Results (February 2008 to November 2026, 226 months)

| | Momentum | Buy and hold |
| --- | --- | --- |
| Return per year | 2.8% | 4.1% |
| Sharpe ratio | 0.34 | 0.42 |
| Worst fall | -22.8% | -31.0% |

| Momentum only | Return per year | Sharpe ratio | Worst fall |
| --- | --- | --- | --- |
| First half | 1.4% | 0.19 | -20.3% |
| Second half | 4.3% | 0.49 | -16.0% |

![Value of $1](results.png)

## What I learned

- Momentum earned less than buying and holding, but its worst fall was smaller.
- It held up better in the crashes of 2008-2009 and early 2020.
- It went nowhere from 2009 to 2014, when trends kept reversing.

## Limitations

- The evidence is weak: a Sharpe ratio of 0.34 over 19 years gives a t-statistic of
  about 1.5, so the profit could be luck.
- Only five markets are tested, all through US-listed funds.
- The cost of borrowing to sell short and the interest earned on cash are ignored.
- This is a backtest on past data, not real trading.
- The 12-month rule was chosen before seeing the results and was not changed after.

## Run it

```
pip install yfinance pandas matplotlib pytest
python get_prices.py
python strategy.py
python -m pytest
```
