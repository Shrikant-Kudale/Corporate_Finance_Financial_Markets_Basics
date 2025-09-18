# Day 18 — Capital Rationing, Mutually Exclusive Projects & Equivalent Annual Annuity (EAA)

**Date:** Thursday, September 18, 2025  
**Level:** Junior / Undergraduate Corporate Finance

## Learning Objectives

- Compare mutually exclusive projects with unequal lives using EAA.
- Allocate a limited budget using the profitability index.
- Compute IRR numerically.

## Theory

For **mutually exclusive** projects with different lives, raw NPV is misleading. The **Equivalent Annual Annuity (EAA)** converts NPV into a level yearly amount, so projects can be compared on the same time basis (assuming replacement).

Under **capital rationing** the budget is binding, so choose the combination of projects with the highest total NPV; the **profitability index (PI)** is a useful ranking guide but only a heuristic for indivisible projects.

## Key Formulas

- $EAA = \dfrac{NPV \cdot r}{1 - (1+r)^{-n}}$
- $PI = \dfrac{PV\ of\ inflows}{Initial\ Investment} = 1 + \dfrac{NPV}{I_0}$
- IRR: the rate where $NPV = 0$

## Python Library Usage Examples

The standard library (`math`, `statistics`) and the scientific stack (`numpy`, `pandas`) appear throughout this course. Quick patterns for today's topic:

```python
import math
import itertools
import numpy as np
import pandas as pd

names = ["A", "B", "C"]
print(list(itertools.combinations(names, 2)))         # all two-project bundles
print(np.round(1 - (1.1) ** -5, 4))
print(pd.DataFrame({"NPV": [30, 45, 20]}, index=names).sort_values("NPV"))
```

## Code Walkthrough (`corp_fin.py`)

The script is split into small, commented functions (one idea each) plus a demo block under `if __name__ == "__main__":`. Rates are decimals (0.08 = 8%).

```python
"""Day 18: Capital Rationing, Mutually Exclusive Projects & Equivalent Annual Annuity."""
from itertools import combinations


def npv(rate, flows):
    """Net present value with flows[0] at time zero."""
    return sum(cf / (1 + rate) ** t for t, cf in enumerate(flows))


def irr(flows, lo=-0.9, hi=10.0):
    """Bisection IRR for conventional (one sign change) cash flows."""
    for _ in range(300):
        mid = (lo + hi) / 2
        if npv(mid, flows) > 0:
            lo = mid                          # NPV still positive -> rate can go higher
        else:
            hi = mid
    return (lo + hi) / 2


def eaa(project_npv, rate, years):
    """Equivalent annual annuity of an NPV over `years`."""
    return project_npv * rate / (1 - (1 + rate) ** -years)


def profitability_index(rate, flows):
    """PV of future inflows divided by the initial outlay."""
    return (npv(rate, flows) - flows[0]) / -flows[0]


def best_bundle(projects, budget):
    """Brute-force the highest-NPV combination within the budget."""
    best_set, best_npv = (), 0.0
    for size in range(1, len(projects) + 1):
        for combo in combinations(projects, size):
            cost = sum(projects[p]["cost"] for p in combo)
            value = sum(projects[p]["npv"] for p in combo)
            if cost <= budget and value > best_npv:
                best_set, best_npv = combo, value
    return best_set, best_npv


if __name__ == "__main__":
    r = 0.10
    a, b = [-100, 50, 50, 50], [-150, 45, 45, 45, 45, 45]
    for name, flows in (("A", a), ("B", b)):
        n_val = npv(r, flows)
        print(name, "NPV:", round(n_val, 2), "EAA:", round(eaa(n_val, r, len(flows) - 1), 2),
              "IRR:", round(irr(flows), 4), "PI:", round(profitability_index(r, flows), 3))
    pool = {"P1": {"cost": 60, "npv": 25}, "P2": {"cost": 50, "npv": 22},
            "P3": {"cost": 40, "npv": 15}}
    chosen, total = best_bundle(pool, 100)
    print("Best bundle under budget 100:", chosen, "total NPV:", total)
```

## How to Use

```bash
cd Day-18
python corp_fin.py
```

Requires Python 3.9+ with `numpy` and `pandas` installed where imported (`pip install numpy pandas`).

## Practice Exercises

1. Project A: NPV 40 over 3 years; Project B: NPV 55 over 5 years; r = 10%. Which has the higher EAA?
2. Budget 100; projects cost 60/NPV 25, 50/NPV 22, 40/NPV 15. Which bundle is best?

Try solving by hand first, then adapt the functions in `corp_fin.py` to check your answers.


> Revision note 1: Revised formula notation and clarified variable names.


> Revision note 2: Added a reminder to double-check units (percent vs decimal).


> Revision note 3: Expanded the practice-exercise hints for self-study.


> Revision note 4: Tidied wording in the theory section for readability.


> Revision note 5: Cross-checked definitions against standard textbook notation.


> Revision note 6: Added a short note on common student mistakes for this topic.
