# Day 19 — Operating Leverage (DOL), Financial Leverage (DFL) & Combined Leverage (DCL)

**Date:** Friday, September 19, 2025  
**Level:** Junior / Undergraduate Corporate Finance

## Learning Objectives

- Compute degree of operating, financial and combined leverage.
- Find the break-even sales volume.
- Estimate EPS sensitivity to sales changes.

## Theory

**Operating leverage** arises from fixed operating costs: a small change in sales causes a larger change in EBIT. **Financial leverage** arises from fixed financing costs (interest): EBIT changes cause larger changes in EPS. **Combined leverage** multiplies the two - total sensitivity of EPS to sales.

High leverage magnifies gains *and* losses. The DOL is highest near break-even.

## Key Formulas

- $DOL = \dfrac{Q(P-V)}{Q(P-V) - F} = \dfrac{Contribution}{EBIT}$
- $DFL = \dfrac{EBIT}{EBIT - Interest}$
- $DCL = DOL \times DFL$
- Break-even: $Q^* = \dfrac{F}{P - V}$

## Python Library Usage Examples

The standard library (`math`, `statistics`) and the scientific stack (`numpy`, `pandas`) appear throughout this course. Quick patterns for today's topic:

```python
import numpy as np
import pandas as pd

pct_sales = np.array([-0.2, -0.1, 0.0, 0.1, 0.2])
dcl = 2.4
print(pct_sales * dcl)                                  # % change in EPS
print(pd.DataFrame({"sales_chg": pct_sales, "eps_chg": pct_sales * dcl}))
```

## Code Walkthrough (`corp_fin.py`)

The script is split into small, commented functions (one idea each) plus a demo block under `if __name__ == "__main__":`. Rates are decimals (0.08 = 8%).

```python
"""Day 19: Operating Leverage (DOL), Financial Leverage (DFL) & Combined Leverage (DCL)."""
import pandas as pd


def contribution(price, variable_cost, quantity):
    """Sales less variable costs."""
    return quantity * (price - variable_cost)


def ebit(price, variable_cost, quantity, fixed_costs):
    """Operating profit."""
    return contribution(price, variable_cost, quantity) - fixed_costs


def breakeven_quantity(price, variable_cost, fixed_costs):
    """Units needed for EBIT = 0."""
    return fixed_costs / (price - variable_cost)


def dol(price, variable_cost, quantity, fixed_costs):
    """Degree of operating leverage = contribution / EBIT."""
    return contribution(price, variable_cost, quantity) / ebit(price, variable_cost, quantity, fixed_costs)


def dfl(ebit_value, interest):
    """Degree of financial leverage = EBIT / (EBIT - interest)."""
    return ebit_value / (ebit_value - interest)


def sensitivity(dcl_value, sales_changes):
    """Estimated % change in EPS for each % change in sales."""
    return pd.DataFrame({"Sales %": sales_changes,
                         "EPS %": [dcl_value * c for c in sales_changes]}).set_index("Sales %")


if __name__ == "__main__":
    p, v, q, fixed, interest = 50.0, 30.0, 10_000, 120_000.0, 30_000.0
    e = ebit(p, v, q, fixed)
    d_op = dol(p, v, q, fixed)
    d_fin = dfl(e, interest)
    d_comb = d_op * d_fin
    print("EBIT:", e, "| Break-even units:", breakeven_quantity(p, v, fixed))
    print("DOL:", round(d_op, 3), "DFL:", round(d_fin, 3), "DCL:", round(d_comb, 3))
    print(sensitivity(d_comb, [-0.15, -0.05, 0.05, 0.15]).round(3))
```

## How to Use

```bash
cd Day-19
python corp_fin.py
```

Requires Python 3.9+ with `numpy` and `pandas` installed where imported (`pip install numpy pandas`).

## Practice Exercises

1. P = 50, V = 30, Q = 10,000, F = 120,000, interest 30,000. Compute DOL, DFL, DCL.
2. Using DCL, estimate the EPS change if sales fall 15%.

Try solving by hand first, then adapt the functions in `corp_fin.py` to check your answers.


> Revision note 1: Revised formula notation and clarified variable names.


> Revision note 2: Added a reminder to double-check units (percent vs decimal).


> Revision note 3: Expanded the practice-exercise hints for self-study.


> Revision note 4: Tidied wording in the theory section for readability.


> Revision note 5: Cross-checked definitions against standard textbook notation.


> Revision note 6: Added a short note on common student mistakes for this topic.


> Revision note 7: Revised formula notation and clarified variable names.
