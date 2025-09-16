# Day 16 — Weighted Average Cost of Capital (WACC) & Hurdle Rate Computation

**Date:** Tuesday, September 16, 2025  
**Level:** Junior / Undergraduate Corporate Finance

## Learning Objectives

- Compute capital structure weights from market values.
- Calculate WACC.
- Use WACC (plus a risk adjustment) as a hurdle rate.

## Theory

**WACC** blends the after-tax cost of each capital source using **market-value** weights. It is the minimum return a project of average risk must earn to satisfy all investors.

Projects riskier than the firm's average should use a **higher hurdle rate**; safer ones a lower rate. Use WACC to discount FCFF; accept projects whose IRR exceeds the hurdle rate (or NPV > 0).

## Key Formulas

- $WACC = w_e k_e + w_d k_d(1-t) + w_p k_p$
- $w_e = \dfrac{E}{E + D + P}$ (market values)
- $Hurdle = WACC + Risk\ Adjustment$

## Python Library Usage Examples

The standard library (`math`, `statistics`) and the scientific stack (`numpy`, `pandas`) appear throughout this course. Quick patterns for today's topic:

```python
import numpy as np
import pandas as pd

w = np.array([0.6, 0.35, 0.05])
c = np.array([0.12, 0.05, 0.09])
print(np.dot(w, c))                                    # weighted average
print(pd.DataFrame({"weight": w, "cost": c}, index=["E", "D", "P"]))
```

## Code Walkthrough (`corp_fin.py`)

The script is split into small, commented functions (one idea each) plus a demo block under `if __name__ == "__main__":`. Rates are decimals (0.08 = 8%).

```python
"""Day 16: Weighted Average Cost of Capital (WACC) & Hurdle Rate Computation."""
import pandas as pd


def capital_weights(equity_mv, debt_mv, preferred_mv=0.0):
    """Market-value weights of each capital source."""
    total = equity_mv + debt_mv + preferred_mv
    return equity_mv / total, debt_mv / total, preferred_mv / total


def wacc(equity_mv, debt_mv, cost_equity, cost_debt, tax_rate,
         preferred_mv=0.0, cost_preferred=0.0):
    """Weighted average of after-tax component costs."""
    we, wd, wp = capital_weights(equity_mv, debt_mv, preferred_mv)
    return we * cost_equity + wd * cost_debt * (1 - tax_rate) + wp * cost_preferred


def hurdle_rate(wacc_value, risk_adjustment=0.0):
    """Project-specific required return."""
    return wacc_value + risk_adjustment


def accept_project(irr, hurdle):
    """Accept when IRR beats the hurdle rate."""
    return irr > hurdle


def wacc_breakdown(equity_mv, debt_mv, ke, kd, tax_rate):
    """Table showing each source's contribution to WACC."""
    we, wd, _ = capital_weights(equity_mv, debt_mv)
    rows = [
        {"Source": "Equity", "Weight": we, "Cost": ke, "Contribution": we * ke},
        {"Source": "Debt (after-tax)", "Weight": wd, "Cost": kd * (1 - tax_rate),
         "Contribution": wd * kd * (1 - tax_rate)},
    ]
    return pd.DataFrame(rows).set_index("Source")


if __name__ == "__main__":
    e, d, ke, kd, t = 600.0, 400.0, 0.12, 0.08, 0.25
    print(wacc_breakdown(e, d, ke, kd, t).round(4))
    w = wacc(e, d, ke, kd, t)
    print("WACC:", round(w, 4))
    h = hurdle_rate(w, 0.02)
    print("Hurdle for a riskier project:", round(h, 4))
    print("Accept IRR 11%?", accept_project(0.11, h))
    print("With preferred:", round(wacc(500, 300, ke, kd, t, 200, 0.09), 4))
```

## How to Use

```bash
cd Day-16
python corp_fin.py
```

Requires Python 3.9+ with `numpy` and `pandas` installed where imported (`pip install numpy pandas`).

## Practice Exercises

1. E = 600, D = 400, ke = 12%, kd = 8%, tax 25%. Compute WACC.
2. A project is riskier than average; add 2%. Should a project with IRR 11% be accepted?

Try solving by hand first, then adapt the functions in `corp_fin.py` to check your answers.


> Revision note 1: Revised formula notation and clarified variable names.


> Revision note 2: Added a reminder to double-check units (percent vs decimal).


> Revision note 3: Expanded the practice-exercise hints for self-study.


> Revision note 4: Tidied wording in the theory section for readability.


> Revision note 5: Cross-checked definitions against standard textbook notation.


> Revision note 6: Added a short note on common student mistakes for this topic.


> Revision note 7: Revised formula notation and clarified variable names.
