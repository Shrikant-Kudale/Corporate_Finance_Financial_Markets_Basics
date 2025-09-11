"""Day 11: Historical Return, Arithmetic vs. Geometric Mean (CAGR) & Volatility."""
import math
import statistics
import numpy as np


def holding_period_return(p0, p1, dividend=0.0):
    """Total return over one period including dividends."""
    return (p1 - p0 + dividend) / p0


def returns_from_prices(prices):
    """Simple period-by-period returns from a price series."""
    p = np.array(prices, dtype=float)
    return p[1:] / p[:-1] - 1


def arithmetic_mean(returns):
    """Average of per-period returns."""
    return float(np.mean(returns))


def geometric_mean(returns):
    """Compound average growth rate per period."""
    growth = np.prod(1 + np.array(returns, dtype=float))
    return float(growth ** (1 / len(returns)) - 1)


def cagr(begin_value, end_value, years):
    """Compound annual growth rate from endpoints."""
    return (end_value / begin_value) ** (1 / years) - 1


def annualized_volatility(returns, periods_per_year=12):
    """Sample standard deviation scaled by the square root of time."""
    return statistics.stdev(returns) * math.sqrt(periods_per_year)


if __name__ == "__main__":
    prices = [100, 104, 99, 108, 112, 109, 118]
    rets = returns_from_prices(prices)
    print("Returns:", np.round(rets, 4))
    print("Arithmetic mean:", round(arithmetic_mean(rets), 5))
    print("Geometric mean :", round(geometric_mean(rets), 5))
    print("Annualised vol (monthly data):", round(annualized_volatility(rets), 4))
    print("CAGR 100 -> 180 in 6y:", round(cagr(100, 180, 6), 4))
    print("Volatility drag example:", round(geometric_mean([0.5, -0.5]), 4))
    print("HPR with dividend:", round(holding_period_return(50, 54, 1.5), 4))
