# Day 15 — Cost of Debt, Cost of Preferred Stock & Cost of Equity Estimation

**Date:** Monday, September 15, 2025  
**Level:** Junior / Undergraduate Corporate Finance

## Learning Objectives

- Estimate the after-tax cost of debt.
- Compute the cost of preferred stock with flotation costs.
- Estimate cost of equity three ways: CAPM, DDM and bond-yield-plus-premium.

## Theory

A firm's cost of each capital source is the return that investors require.

- **Debt:** interest is tax deductible, so the after-tax cost is $k_d(1-t)$. Use the current market yield, not the old coupon.
- **Preferred stock:** a perpetuity of fixed dividends; adjust the price for flotation costs.
- **Equity:** unobservable, so estimate it. Use several methods and compare.

## Key Formulas

- $k_d^{after} = k_d(1 - t)$, approx. $k_d = \dfrac{C + (F-P)/n}{(F+P)/2}$
- $k_p = \dfrac{D_p}{P_p(1 - f)}$
- CAPM: $k_e = R_f + \beta\,MRP$
- DDM: $k_e = \dfrac{D_1}{P_0} + g$
- Bond-yield-plus: $k_e = k_d + premium$

## Python Library Usage Examples

The standard library (`math`, `statistics`) and the scientific stack (`numpy`, `pandas`) appear throughout this course. Quick patterns for today's topic:

```python
import math
import statistics
import numpy as np
import pandas as pd

estimates = [0.118, 0.125, 0.121]
print(statistics.mean(estimates), statistics.stdev(estimates))
print(np.round(np.mean(estimates), 4))
print(pd.Series(estimates, index=["CAPM", "DDM", "BYP"]))
```

## Code Walkthrough (`corp_fin.py`)

The script is split into small, commented functions (one idea each) plus a demo block under `if __name__ == "__main__":`. Rates are decimals (0.08 = 8%).

```python
"""Day 15: Cost of Debt, Cost of Preferred Stock & Cost of Equity Estimation."""
import statistics


def approx_ytm(face, coupon_rate, price, years):
    """Quick approximation of yield to maturity."""
    coupon = face * coupon_rate
    return (coupon + (face - price) / years) / ((face + price) / 2)


def after_tax_cost_of_debt(pre_tax_cost, tax_rate):
    """Interest tax shield lowers the effective cost of debt."""
    return pre_tax_cost * (1 - tax_rate)


def cost_of_preferred(dividend, price, flotation_cost=0.0):
    """Preferred stock behaves like a perpetuity of fixed dividends."""
    return dividend / (price * (1 - flotation_cost))


def cost_of_equity_capm(risk_free, beta, market_risk_premium):
    """CAPM required return on equity."""
    return risk_free + beta * market_risk_premium


def cost_of_equity_ddm(next_dividend, price, growth):
    """Dividend-growth estimate of the cost of equity."""
    return next_dividend / price + growth


def cost_of_equity_bond_yield_plus(bond_yield, risk_premium):
    """Judgemental premium over the firm's own long-term debt yield."""
    return bond_yield + risk_premium


if __name__ == "__main__":
    kd = approx_ytm(1000, 0.07, 940, 8)
    print("Pre-tax kd:", round(kd, 4), "| after-tax:", round(after_tax_cost_of_debt(kd, 0.25), 4))
    print("Cost of preferred:", round(cost_of_preferred(6.0, 75.0, 0.03), 4))
    capm = cost_of_equity_capm(0.04, 1.2, 0.06)
    ddm = cost_of_equity_ddm(2.10, 40.0, 0.06)
    byp = cost_of_equity_bond_yield_plus(kd, 0.04)
    print("CAPM:", round(capm, 4), "DDM:", round(ddm, 4), "BYP:", round(byp, 4))
    print("Average estimate:", round(statistics.mean([capm, ddm, byp]), 4))
```

## How to Use

```bash
cd Day-15
python corp_fin.py
```

Requires Python 3.9+ with `numpy` and `pandas` installed where imported (`pip install numpy pandas`).

## Practice Exercises

1. Bond: coupon 7%, face 1,000, price 940, 8 years left, tax 25%. Estimate after-tax kd.
2. Preferred pays 6 per share, sells for 75, flotation 3%. Find kp.

Try solving by hand first, then adapt the functions in `corp_fin.py` to check your answers.


> Revision note 1: Revised formula notation and clarified variable names.


> Revision note 2: Added a reminder to double-check units (percent vs decimal).


> Revision note 3: Expanded the practice-exercise hints for self-study.


> Revision note 4: Tidied wording in the theory section for readability.


> Revision note 5: Cross-checked definitions against standard textbook notation.
