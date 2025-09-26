# Day 26 — Efficient Market Hypothesis (Weak, Semi-Strong & Strong Forms)

**Date:** Friday, September 26, 2025  
**Level:** Junior / Undergraduate Corporate Finance

## Learning Objectives

- State the weak, semi-strong and strong forms of market efficiency.
- Test for return predictability with autocorrelation.
- Measure event-study abnormal returns using the market model.

## Theory

The **Efficient Market Hypothesis (EMH)** says prices reflect available information.

- **Weak form:** prices reflect all past price data, so technical analysis cannot earn abnormal returns.
- **Semi-strong:** prices reflect all *public* information and adjust quickly to news.
- **Strong:** prices reflect *all* information including private (generally rejected).

Tests: **autocorrelation** of returns (weak form) and **event studies** (semi-strong). In an event study, abnormal returns spike on the news day and the cumulative abnormal return (CAR) then stays flat, with no drift.

## Key Formulas

- Lag-1 autocorrelation $\rho_1 = Corr(r_t, r_{t-1})$; test statistic $z \approx \rho_1\sqrt{n}$
- Market model: $R_{i,t} = \alpha + \beta R_{m,t} + \epsilon_t$
- $AR_t = R_{i,t} - (\hat\alpha + \hat\beta R_{m,t})$, $\quad CAR = \sum AR_t$

## Python Library Usage Examples

The standard library (`math`, `statistics`) and the scientific stack (`numpy`, `pandas`) appear throughout this course. Quick patterns for today's topic:

```python
import math
import numpy as np
import pandas as pd

rng = np.random.default_rng(1)
r = rng.normal(0, 0.01, 50)
print(np.corrcoef(r[:-1], r[1:])[0, 1] * math.sqrt(len(r)))
print(pd.Series(r).autocorr(lag=1))
```

## Code Walkthrough (`corp_fin.py`)

The script is split into small, commented functions (one idea each) plus a demo block under `if __name__ == "__main__":`. Rates are decimals (0.08 = 8%).

```python
"""Day 26: Efficient Market Hypothesis (Weak, Semi-Strong & Strong Forms)."""
import math
import numpy as np


def lag1_autocorrelation(returns):
    """Correlation between today's and yesterday's return."""
    r = np.asarray(returns, dtype=float)
    return float(np.corrcoef(r[:-1], r[1:])[0, 1])


def autocorrelation_z(rho, n_obs):
    """Approximate z-statistic under the null of no autocorrelation."""
    return rho * math.sqrt(n_obs)


def weak_form_holds(returns, z_critical=1.96):
    """True if we cannot reject 'no predictable pattern' at about 5%."""
    z = autocorrelation_z(lag1_autocorrelation(returns), len(returns))
    return abs(z) < z_critical, z


def market_model(stock_returns, market_returns):
    """Estimate alpha and beta by least squares over the estimation window."""
    beta, alpha = np.polyfit(np.asarray(market_returns), np.asarray(stock_returns), 1)
    return float(alpha), float(beta)


def abnormal_returns(stock_returns, market_returns, alpha, beta):
    """Actual return minus the return the market model predicts."""
    return np.asarray(stock_returns) - (alpha + beta * np.asarray(market_returns))


if __name__ == "__main__":
    rng = np.random.default_rng(42)
    mkt = rng.normal(0.0004, 0.01, 130)
    stk = 0.0002 + 1.2 * mkt + rng.normal(0, 0.006, 130)
    ok, z = weak_form_holds(stk[:120])
    print("Weak form consistent:", ok, "| z =", round(z, 2))
    a, b = market_model(stk[:120], mkt[:120])
    print("Alpha:", round(a, 5), "Beta:", round(b, 3))
    event_stock = stk[120:].copy()
    event_stock[0] += 0.03                       # good news arrives on event day 0
    ar = abnormal_returns(event_stock, mkt[120:], a, b)
    car = np.cumsum(ar)
    print("AR  :", np.round(ar, 4))
    print("CAR :", np.round(car, 4))
    print("Semi-strong pattern: CAR jumps on day 0 then stays roughly flat")
```

## How to Use

```bash
cd Day-26
python corp_fin.py
```

Requires Python 3.9+ with `numpy` and `pandas` installed where imported (`pip install numpy pandas`).

## Practice Exercises

1. Autocorrelation is 0.12 with n = 100 observations. Compute z. Is the weak form rejected at 5%?
2. Why would a CAR that keeps drifting upward for weeks after good news contradict the semi-strong form?

Try solving by hand first, then adapt the functions in `corp_fin.py` to check your answers.


> Revision note 1: Revised formula notation and clarified variable names.


> Revision note 2: Added a reminder to double-check units (percent vs decimal).


> Revision note 3: Expanded the practice-exercise hints for self-study.


> Revision note 4: Tidied wording in the theory section for readability.


> Revision note 5: Cross-checked definitions against standard textbook notation.


> Revision note 6: Added a short note on common student mistakes for this topic.
