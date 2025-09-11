# Day 11 — Historical Return, Arithmetic vs. Geometric Mean (CAGR) & Volatility

**Date:** Thursday, September 11, 2025  
**Level:** Junior / Undergraduate Corporate Finance

## Learning Objectives

- Compute holding-period, arithmetic and geometric returns.
- Convert growth into CAGR.
- Measure and annualise volatility.

## Theory

The **arithmetic mean** is the simple average return and is the best single-period forecast. The **geometric mean** (compound growth rate) is the return you actually earned over many periods; it is always lower than the arithmetic mean when returns vary. **CAGR** is the geometric mean computed from start and end values.

**Volatility** is the standard deviation of returns. To annualise, multiply by $\sqrt{N}$ where $N$ is periods per year (12 for months, 252 for trading days).

## Key Formulas

- $HPR = \dfrac{P_1 - P_0 + D}{P_0}$
- $\bar r_{arith} = \dfrac{1}{n}\sum r_i$, $\quad \bar r_{geo} = \left[\prod (1+r_i)\right]^{1/n} - 1$
- $CAGR = \left(\dfrac{V_{end}}{V_{begin}}\right)^{1/years} - 1$
- $\sigma_{annual} = \sigma_{period}\sqrt{N}$

## Python Library Usage Examples

The standard library (`math`, `statistics`) and the scientific stack (`numpy`, `pandas`) appear throughout this course. Quick patterns for today's topic:

```python
import math
import statistics
import numpy as np
import pandas as pd

r = np.array([0.10, -0.05, 0.08, 0.02])
print(r.mean(), np.prod(1 + r) ** (1 / len(r)) - 1)   # arithmetic vs geometric
print(statistics.stdev(r) * math.sqrt(12))            # annualised volatility
print(pd.Series(r).cumsum())
```

## Code Walkthrough (`corp_fin.py`)

The script is split into small, commented functions (one idea each) plus a demo block under `if __name__ == "__main__":`. Rates are decimals (0.08 = 8%).

```python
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
```

## How to Use

```bash
cd Day-11
python corp_fin.py
```

Requires Python 3.9+ with `numpy` and `pandas` installed where imported (`pip install numpy pandas`).

## Practice Exercises

1. Returns are +50% then -50%. Compute arithmetic and geometric means. Which tells the truth about wealth?
2. A fund grew from 100 to 180 in 6 years. Compute the CAGR.

Try solving by hand first, then adapt the functions in `corp_fin.py` to check your answers.


> Revision note 1: Revised formula notation and clarified variable names.


> Revision note 2: Added a reminder to double-check units (percent vs decimal).


> Revision note 3: Expanded the practice-exercise hints for self-study.


> Revision note 4: Tidied wording in the theory section for readability.


> Revision note 5: Cross-checked definitions against standard textbook notation.


> Revision note 6: Added a short note on common student mistakes for this topic.


> Revision note 7: Revised formula notation and clarified variable names.
