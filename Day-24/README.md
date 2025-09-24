# Day 24 — Accounts Receivable Credit Policy & Cash Budgeting Basics

**Date:** Wednesday, September 24, 2025  
**Level:** Junior / Undergraduate Corporate Finance

## Learning Objectives

- Evaluate a change in credit policy.
- Compute the cost of forgoing a cash discount.
- Prepare a simple monthly cash budget.

## Theory

**Credit policy** (terms, standards, collection) trades extra sales against extra receivables investment, carrying costs and bad debts. Evaluate the *incremental* net benefit.

A discount such as **2/10 net 30** is expensive credit if skipped: the implied annual rate is far above typical borrowing costs, so paying early is usually wise.

A **cash budget** forecasts collections and payments to show borrowing needs or surplus cash each month.

## Key Formulas

- Cost of skipping discount: $\dfrac{d}{1-d} \times \dfrac{365}{N - D}$
- Effective annual rate: $\left(1 + \dfrac{d}{1-d}\right)^{365/(N-D)} - 1$
- Net benefit $= \Delta S(1-v) - k\,\Delta AR_{cost} - \Delta BadDebt$
- Ending cash $=$ Beginning $+$ Collections $-$ Disbursements

## Python Library Usage Examples

The standard library (`math`, `statistics`) and the scientific stack (`numpy`, `pandas`) appear throughout this course. Quick patterns for today's topic:

```python
import math
import numpy as np
import pandas as pd

sales = np.array([100, 120, 140])
print(0.4 * sales[1:] + 0.6 * sales[:-1])              # simple collection pattern
print(math.pow(1 + 0.02 / 0.98, 365 / 20) - 1)         # effective rate of 2/10 net 30
print(pd.DataFrame({"sales": sales}).T)
```

## Code Walkthrough (`corp_fin.py`)

The script is split into small, commented functions (one idea each) plus a demo block under `if __name__ == "__main__":`. Rates are decimals (0.08 = 8%).

```python
"""Day 24: Accounts Receivable Credit Policy & Cash Budgeting Basics."""
import pandas as pd


def discount_cost_simple(discount, discount_days, net_days):
    """Approximate annual cost of forgoing a cash discount."""
    return discount / (1 - discount) * 365 / (net_days - discount_days)


def discount_cost_effective(discount, discount_days, net_days):
    """Compounded (effective) annual cost of forgoing the discount."""
    return (1 + discount / (1 - discount)) ** (365 / (net_days - discount_days)) - 1


def credit_policy_benefit(old_sales, new_sales, old_dso, new_dso, var_cost_ratio,
                          carrying_rate, old_bad_pct, new_bad_pct):
    """Incremental annual profit from moving to a looser credit policy."""
    extra_margin = (new_sales - old_sales) * (1 - var_cost_ratio)
    ar_old = old_sales * old_dso / 365
    ar_new = new_sales * new_dso / 365
    carrying = carrying_rate * var_cost_ratio * (ar_new - ar_old)   # finance variable cost only
    bad_debt = new_sales * new_bad_pct - old_sales * old_bad_pct
    return extra_margin - carrying - bad_debt


def cash_budget(sales, purchases, expenses, opening_cash, min_cash, collect_now=0.4):
    """Monthly budget; sales[0] is the prior month, later entries are budget months."""
    rows, cash = [], opening_cash
    for i in range(1, len(sales)):
        collections = collect_now * sales[i] + (1 - collect_now) * sales[i - 1]
        disbursements = purchases[i - 1] + expenses[i - 1]
        ending = cash + collections - disbursements
        borrow = max(min_cash - ending, 0.0)
        rows.append({"Month": i, "Beginning": cash, "Collections": collections,
                     "Disbursements": disbursements, "Borrowing": borrow,
                     "Ending": ending + borrow})
        cash = ending + borrow
    return pd.DataFrame(rows).set_index("Month")


if __name__ == "__main__":
    print("2/10 net 30 simple:", round(discount_cost_simple(0.02, 10, 30), 4))
    print("2/10 net 30 effective:", round(discount_cost_effective(0.02, 10, 30), 4))
    gain = credit_policy_benefit(10_000_000, 11_000_000, 30, 45, 0.70, 0.10, 0.01, 0.02)
    print("Incremental benefit of looser credit:", round(gain, 2))
    budget = cash_budget([300, 320, 350, 280], [200, 230, 190], [60, 60, 60], 40, 30)
    print(budget.round(1))
```

## How to Use

```bash
cd Day-24
python corp_fin.py
```

Requires Python 3.9+ with `numpy` and `pandas` installed where imported (`pip install numpy pandas`).

## Practice Exercises

1. Terms 2/10 net 30. Compute the approximate and effective annual cost of not taking the discount.
2. Why must the carrying cost of receivables be based on variable cost, not sales?

Try solving by hand first, then adapt the functions in `corp_fin.py` to check your answers.


> Revision note 1: Revised formula notation and clarified variable names.


> Revision note 2: Added a reminder to double-check units (percent vs decimal).


> Revision note 3: Expanded the practice-exercise hints for self-study.


> Revision note 4: Tidied wording in the theory section for readability.


> Revision note 5: Cross-checked definitions against standard textbook notation.


> Revision note 6: Added a short note on common student mistakes for this topic.
