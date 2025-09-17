# Day 17 — Capital Budgeting — Estimating Incremental Operating Cash Flows

**Date:** Wednesday, September 17, 2025  
**Level:** Junior / Undergraduate Corporate Finance

## Learning Objectives

- Identify relevant incremental cash flows.
- Compute initial outlay, operating cash flow and terminal cash flow.
- Evaluate a project with NPV and payback.

## Theory

Capital budgeting uses **incremental after-tax cash flows**: only cash that changes because of the project. Include working-capital investment and the after-tax salvage value; exclude **sunk costs**; include **opportunity costs** and side effects (cannibalisation). Do **not** subtract financing costs; they are captured in the discount rate.

Depreciation is non-cash but creates a **tax shield**, hence the add-back in the OCF formula.

## Key Formulas

- $OCF = (Revenue - Cash\ Costs - Dep)(1-t) + Dep$
- Initial outlay $= Equipment + Installation + \Delta NWC$
- After-tax salvage $= S - (S - BV)\,t$
- $NPV = \sum \dfrac{CF_t}{(1+r)^t} - CF_0$

## Python Library Usage Examples

The standard library (`math`, `statistics`) and the scientific stack (`numpy`, `pandas`) appear throughout this course. Quick patterns for today's topic:

```python
import math
import numpy as np
import pandas as pd

cf = np.array([-1000, 400, 400, 400, 400])
print(cf.cumsum())                                    # cumulative cash for payback
print((cf / 1.1 ** np.arange(len(cf))).sum())         # NPV at 10%
print(pd.Series(cf, name="cash flow"))
```

## Code Walkthrough (`corp_fin.py`)

The script is split into small, commented functions (one idea each) plus a demo block under `if __name__ == "__main__":`. Rates are decimals (0.08 = 8%).

```python
"""Day 17: Capital Budgeting - Estimating Incremental Operating Cash Flows."""
import pandas as pd


def operating_cash_flow(revenue, cash_costs, depreciation, tax_rate):
    """After-tax operating cash flow including the depreciation tax shield."""
    return (revenue - cash_costs - depreciation) * (1 - tax_rate) + depreciation


def initial_outlay(equipment, installation, nwc_investment):
    """Time-0 cash outflow (returned as a negative number)."""
    return -(equipment + installation + nwc_investment)


def terminal_cash_flow(salvage, book_value, tax_rate, nwc_recovered):
    """After-tax salvage proceeds plus recovery of working capital."""
    tax_on_gain = (salvage - book_value) * tax_rate
    return salvage - tax_on_gain + nwc_recovered


def npv(rate, flows):
    """Net present value; flows[0] occurs today."""
    return sum(cf / (1 + rate) ** t for t, cf in enumerate(flows))


def payback_period(flows):
    """Years until cumulative cash flow turns positive (None if never)."""
    cumulative = flows[0]
    for t in range(1, len(flows)):
        if cumulative + flows[t] >= 0:
            return t - 1 + (-cumulative) / flows[t]   # linear interpolation inside year t
        cumulative += flows[t]
    return None


def build_cash_flows(equipment, install, nwc, revenues, costs, tax_rate, salvage, years):
    """Assemble the full project cash flow vector with straight-line depreciation."""
    depreciation = (equipment + install) / years
    book_value = (equipment + install) - depreciation * years     # zero here
    flows = [initial_outlay(equipment, install, nwc)]
    for t in range(years):
        flows.append(operating_cash_flow(revenues[t], costs[t], depreciation, tax_rate))
    flows[-1] += terminal_cash_flow(salvage, book_value, tax_rate, nwc)
    return flows


if __name__ == "__main__":
    flows = build_cash_flows(900, 100, 50, [500, 520, 540, 560], [280, 285, 290, 295],
                             0.30, 60, 4)
    table = pd.DataFrame({"Year": range(len(flows)), "CashFlow": flows}).set_index("Year")
    print(table.round(1))
    print("NPV @ 10%:", round(npv(0.10, flows), 2))
    print("Payback (years):", round(payback_period(flows), 2))
```

## How to Use

```bash
cd Day-17
python corp_fin.py
```

Requires Python 3.9+ with `numpy` and `pandas` installed where imported (`pip install numpy pandas`).

## Practice Exercises

1. Revenue 500, cash costs 280, depreciation 80, tax 30%. Compute OCF.
2. Sell equipment for 60 with book value 40 and tax 30%. What is the after-tax salvage?

Try solving by hand first, then adapt the functions in `corp_fin.py` to check your answers.


> Revision note 1: Revised formula notation and clarified variable names.


> Revision note 2: Added a reminder to double-check units (percent vs decimal).


> Revision note 3: Expanded the practice-exercise hints for self-study.


> Revision note 4: Tidied wording in the theory section for readability.


> Revision note 5: Cross-checked definitions against standard textbook notation.


> Revision note 6: Added a short note on common student mistakes for this topic.
