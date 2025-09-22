# Day 22 — Working Capital Management & Cash Conversion Cycle ($CCC = DIO + DSO - DPO$)

**Date:** Monday, September 22, 2025  
**Level:** Junior / Undergraduate Corporate Finance

## Learning Objectives

- Compute DIO, DSO and DPO.
- Compute the Cash Conversion Cycle.
- Estimate the cost of financing working capital.

## Theory

**Working capital management** keeps enough liquidity to operate without tying up excess cash. The **Cash Conversion Cycle (CCC)** measures how many days cash is locked in operations: days to sell inventory, plus days to collect receivables, minus days the firm takes to pay suppliers.

A shorter (or negative) CCC means less external financing is needed. Levers: reduce inventory, speed collections, stretch payables (without damaging supplier relationships).

## Key Formulas

- $DIO = \dfrac{Inventory}{COGS} \times 365$
- $DSO = \dfrac{Receivables}{Revenue} \times 365$
- $DPO = \dfrac{Payables}{COGS} \times 365$
- $CCC = DIO + DSO - DPO$

## Python Library Usage Examples

The standard library (`math`, `statistics`) and the scientific stack (`numpy`, `pandas`) appear throughout this course. Quick patterns for today's topic:

```python
import numpy as np
import pandas as pd

dio, dso, dpo = np.array([60, 45]), np.array([40, 30]), np.array([35, 50])
print(dio + dso - dpo)                              # CCC for two firms
print(pd.DataFrame({"DIO": dio, "DSO": dso, "DPO": dpo}, index=["X", "Y"]))
```

## Code Walkthrough (`corp_fin.py`)

The script is split into small, commented functions (one idea each) plus a demo block under `if __name__ == "__main__":`. Rates are decimals (0.08 = 8%).

```python
"""Day 22: Working Capital Management & Cash Conversion Cycle (CCC = DIO + DSO - DPO)."""
import pandas as pd


def days_inventory(inventory, cogs, days=365):
    """Average days to turn inventory into sales."""
    return inventory / cogs * days


def days_sales_outstanding(receivables, revenue, days=365):
    """Average days to collect from customers."""
    return receivables / revenue * days


def days_payables(payables, cogs, days=365):
    """Average days taken to pay suppliers."""
    return payables / cogs * days


def cash_conversion_cycle(dio, dso, dpo):
    """Days cash is tied up in operations."""
    return dio + dso - dpo


def net_working_capital_investment(inventory, receivables, payables):
    """Operating cash tied up in the working capital cycle."""
    return inventory + receivables - payables


def financing_cost(investment, annual_rate):
    """Yearly cost of funding the working capital investment."""
    return investment * annual_rate


def analyze(name, f):
    """Compute all cycle metrics for one firm."""
    dio = days_inventory(f["inv"], f["cogs"])
    dso = days_sales_outstanding(f["ar"], f["rev"])
    dpo = days_payables(f["ap"], f["cogs"])
    nwc = net_working_capital_investment(f["inv"], f["ar"], f["ap"])
    return pd.Series({"DIO": dio, "DSO": dso, "DPO": dpo,
                      "CCC": cash_conversion_cycle(dio, dso, dpo),
                      "NWC Investment": nwc}, name=name)


if __name__ == "__main__":
    firms = {
        "SlowCo": dict(inv=300, ar=250, ap=180, cogs=1800, rev=2400),
        "LeanCo": dict(inv=150, ar=160, ap=210, cogs=1800, rev=2400),
    }
    table = pd.DataFrame([analyze(n, f) for n, f in firms.items()])
    print(table.round(1))
    for name in table.index:
        cost = financing_cost(table.loc[name, "NWC Investment"], 0.10)
        print(f"{name}: annual financing cost at 10% = {cost:.1f}")
```

## How to Use

```bash
cd Day-22
python corp_fin.py
```

Requires Python 3.9+ with `numpy` and `pandas` installed where imported (`pip install numpy pandas`).

## Practice Exercises

1. Inventory 300, receivables 250, payables 180; COGS 1,800, revenue 2,400. Compute CCC.
2. If the cost of funds is 10%, what is the annual financing cost of the net working capital?

Try solving by hand first, then adapt the functions in `corp_fin.py` to check your answers.


> Revision note 1: Revised formula notation and clarified variable names.


> Revision note 2: Added a reminder to double-check units (percent vs decimal).


> Revision note 3: Expanded the practice-exercise hints for self-study.


> Revision note 4: Tidied wording in the theory section for readability.


> Revision note 5: Cross-checked definitions against standard textbook notation.


> Revision note 6: Added a short note on common student mistakes for this topic.


> Revision note 7: Revised formula notation and clarified variable names.
