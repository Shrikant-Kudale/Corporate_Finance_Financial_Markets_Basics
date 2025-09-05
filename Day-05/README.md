# Day 05 — Free Cash Flow to Firm (FCFF) & Free Cash Flow to Equity (FCFE)

**Date:** Friday, September 05, 2025  
**Level:** Junior / Undergraduate Corporate Finance

## Learning Objectives

- Compute FCFF from EBIT and from net income.
- Compute FCFE and relate it to FCFF.
- Understand why free cash flow, not accounting profit, drives valuation.

## Theory

**Free cash flow** is cash available to investors after the firm funds its operating needs and reinvestment.

- **FCFF** goes to *all* capital providers (debt + equity) and is discounted at WACC.
- **FCFE** goes to equity holders only and is discounted at the cost of equity.

Reinvestment = capital expenditure plus the increase in net working capital (NWC), net of depreciation add-back.

## Key Formulas

- $FCFF = EBIT(1-t) + Dep - CapEx - \Delta NWC$
- $FCFF = NI + Dep + Int(1-t) - CapEx - \Delta NWC$
- $FCFE = FCFF - Int(1-t) + Net\ Borrowing$

## Python Library Usage Examples

The standard library (`math`, `statistics`) and the scientific stack (`numpy`, `pandas`) appear throughout this course. Quick patterns for today's topic:

```python
import numpy as np
import pandas as pd
import statistics

fcff = np.array([120, 135, 150])
print(fcff.cumsum(), fcff.mean())
print(statistics.pstdev(fcff))
print(pd.DataFrame({"year": [1, 2, 3], "FCFF": fcff}).set_index("year"))
```

## Code Walkthrough (`corp_fin.py`)

The script is split into small, commented functions (one idea each) plus a demo block under `if __name__ == "__main__":`. Rates are decimals (0.08 = 8%).

```python
"""Day 05: Free Cash Flow to Firm (FCFF) & Free Cash Flow to Equity (FCFE)."""
import pandas as pd


def fcff_from_ebit(ebit, tax_rate, depreciation, capex, delta_nwc):
    """Cash flow available to all capital providers."""
    return ebit * (1 - tax_rate) + depreciation - capex - delta_nwc


def fcff_from_net_income(net_income, depreciation, interest, tax_rate, capex, delta_nwc):
    """Same quantity, starting from net income (add back after-tax interest)."""
    return net_income + depreciation + interest * (1 - tax_rate) - capex - delta_nwc


def fcfe_from_fcff(fcff, interest, tax_rate, net_borrowing):
    """Equity holders get FCFF minus after-tax interest plus new debt raised."""
    return fcff - interest * (1 - tax_rate) + net_borrowing


def fcfe_direct(net_income, depreciation, capex, delta_nwc, net_borrowing):
    """Direct route from net income."""
    return net_income + depreciation - capex - delta_nwc + net_borrowing


def fcf_table(years, ebit, tax_rate, dep, capex, d_nwc, interest, net_borrowing):
    """Build a multi-year FCFF / FCFE table with pandas."""
    rows = []
    for i, year in enumerate(years):
        f = fcff_from_ebit(ebit[i], tax_rate, dep[i], capex[i], d_nwc[i])
        e = fcfe_from_fcff(f, interest[i], tax_rate, net_borrowing[i])
        rows.append({"Year": year, "FCFF": f, "FCFE": e})
    return pd.DataFrame(rows).set_index("Year")


if __name__ == "__main__":
    t = 0.25
    ebit, interest = 200.0, 20.0
    ni = (ebit - interest) * (1 - t)
    f1 = fcff_from_ebit(ebit, t, 40, 70, 15)
    f2 = fcff_from_net_income(ni, 40, interest, t, 70, 15)
    print("FCFF (EBIT route):", round(f1, 2), "| (NI route):", round(f2, 2))
    print("FCFE (from FCFF):", round(fcfe_from_fcff(f1, interest, t, 30), 2))
    print("FCFE (direct):   ", round(fcfe_direct(ni, 40, 70, 15, 30), 2))
    table = fcf_table([2026, 2027, 2028], [200, 220, 245], t, [40, 42, 45],
                      [70, 75, 80], [15, 16, 18], [20, 20, 19], [30, 10, 0])
    print(table.round(1))
```

## How to Use

```bash
cd Day-05
python corp_fin.py
```

Requires Python 3.9+ with `numpy` and `pandas` installed where imported (`pip install numpy pandas`).

## Practice Exercises

1. EBIT 200, tax 25%, Dep 40, CapEx 70, increase in NWC 15. Find FCFF.
2. Interest is 20, net borrowing is 30. Find FCFE from the FCFF in exercise 1.

Try solving by hand first, then adapt the functions in `corp_fin.py` to check your answers.


> Revision note 1: Revised formula notation and clarified variable names.


> Revision note 2: Added a reminder to double-check units (percent vs decimal).


> Revision note 3: Expanded the practice-exercise hints for self-study.


> Revision note 4: Tidied wording in the theory section for readability.


> Revision note 5: Cross-checked definitions against standard textbook notation.
