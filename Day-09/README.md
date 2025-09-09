# Day 09 — Equity Valuation — Dividend Discount Model (DDM) & Gordon Growth Model

**Date:** Tuesday, September 09, 2025  
**Level:** Junior / Undergraduate Corporate Finance

## Learning Objectives

- Value a stock as the PV of expected dividends.
- Apply the Gordon Growth Model for constant growth.
- Estimate sustainable growth and implied required return.

## Theory

The **Dividend Discount Model (DDM)** values a share as the present value of all future dividends. With dividends growing at a constant rate $g$ forever (and $r > g$), the sum collapses to the **Gordon Growth Model**.

Growth is limited by profitability and retention: **sustainable growth = ROE x retention ratio**. For firms with a high-growth phase followed by stable growth, use a **two-stage DDM**.

## Key Formulas

- $P_0 = \sum_{t=1}^{\infty} \dfrac{D_t}{(1+r)^t}$
- Gordon: $P_0 = \dfrac{D_1}{r - g}$, with $D_1 = D_0(1+g)$
- Implied return: $r = \dfrac{D_1}{P_0} + g$
- $g = ROE \times b$

## Python Library Usage Examples

The standard library (`math`, `statistics`) and the scientific stack (`numpy`, `pandas`) appear throughout this course. Quick patterns for today's topic:

```python
import math
import numpy as np
import pandas as pd

d0, g = 2.0, 0.05
divs = d0 * (1 + g) ** np.arange(1, 6)
print(divs.round(3), math.fsum(divs))
print(pd.Series(divs, index=range(1, 6), name="dividend"))
```

## Code Walkthrough (`corp_fin.py`)

The script is split into small, commented functions (one idea each) plus a demo block under `if __name__ == "__main__":`. Rates are decimals (0.08 = 8%).

```python
"""Day 09: Equity Valuation - Dividend Discount Model & Gordon Growth Model."""


def gordon_growth(d0, growth, required_return):
    """Constant-growth DDM; requires required_return > growth."""
    if required_return <= growth:
        raise ValueError("required return must exceed growth rate")
    d1 = d0 * (1 + growth)
    return d1 / (required_return - growth)


def ddm_finite(dividends, required_return, terminal_price=0.0):
    """PV of an explicit dividend list plus an optional terminal price."""
    n = len(dividends)
    pv = sum(d / (1 + required_return) ** t for t, d in enumerate(dividends, start=1))
    return pv + terminal_price / (1 + required_return) ** n


def two_stage_ddm(d0, g_high, years_high, g_stable, required_return):
    """High growth for N years, then Gordon growth forever."""
    pv, d = 0.0, d0
    for t in range(1, years_high + 1):
        d *= 1 + g_high
        pv += d / (1 + required_return) ** t
    terminal = gordon_growth(d, g_stable, required_return)   # value at end of year N
    return pv + terminal / (1 + required_return) ** years_high


def sustainable_growth(roe, payout_ratio):
    """g = ROE x retention ratio."""
    return roe * (1 - payout_ratio)


def implied_return(price, d0, growth):
    """Market-implied required return from the Gordon model."""
    return d0 * (1 + growth) / price + growth


if __name__ == "__main__":
    p0 = gordon_growth(2.00, 0.05, 0.11)
    print("Gordon value:", round(p0, 2))
    print("Finite DDM:", round(ddm_finite([2.1, 2.2, 2.3], 0.11, terminal_price=30.0), 2))
    print("Two-stage:", round(two_stage_ddm(2.0, 0.15, 5, 0.04, 0.11), 2))
    g = sustainable_growth(0.15, 0.40)
    print("Sustainable growth:", round(g, 4))
    print("Implied return at price 38:", round(implied_return(38.0, 2.0, 0.05), 4))
```

## How to Use

```bash
cd Day-09
python corp_fin.py
```

Requires Python 3.9+ with `numpy` and `pandas` installed where imported (`pip install numpy pandas`).

## Practice Exercises

1. D0 = 2.00, g = 5%, r = 11%. Find P0 with the Gordon model.
2. ROE = 15% and payout = 40%. What is the sustainable growth rate?

Try solving by hand first, then adapt the functions in `corp_fin.py` to check your answers.


> Revision note 1: Revised formula notation and clarified variable names.


> Revision note 2: Added a reminder to double-check units (percent vs decimal).


> Revision note 3: Expanded the practice-exercise hints for self-study.


> Revision note 4: Tidied wording in the theory section for readability.


> Revision note 5: Cross-checked definitions against standard textbook notation.
