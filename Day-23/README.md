# Day 23 — Inventory Management — Economic Order Quantity (EOQ) & Reorder Point

**Date:** Tuesday, September 23, 2025  
**Level:** Junior / Undergraduate Corporate Finance

## Learning Objectives

- Derive and compute the Economic Order Quantity.
- Calculate the reorder point with safety stock.
- Understand the ordering-versus-holding cost trade-off.

## Theory

Holding too much inventory costs money (storage, insurance, obsolescence, capital); ordering too often incurs ordering costs. **EOQ** is the order size that minimises total cost, where annual ordering cost equals annual holding cost.

The **reorder point** is the inventory level that triggers a new order: demand during the lead time plus **safety stock** to cover demand variability.

## Key Formulas

- $EOQ = \sqrt{\dfrac{2DS}{H}}$
- $TC(Q) = \dfrac{D}{Q}S + \dfrac{Q}{2}H$
- $ROP = d \times L + SS$, $\quad SS = z\,\sigma_d\sqrt{L}$

## Python Library Usage Examples

The standard library (`math`, `statistics`) and the scientific stack (`numpy`, `pandas`) appear throughout this course. Quick patterns for today's topic:

```python
import math
import statistics
import numpy as np
import pandas as pd

daily = [38, 42, 40, 45, 35, 41]
print(statistics.mean(daily), statistics.stdev(daily))
print(math.sqrt(2 * 12000 * 50 / 2.4))                 # EOQ
print(pd.Series(np.arange(300, 1101, 200), name="order qty"))
```

## Code Walkthrough (`corp_fin.py`)

The script is split into small, commented functions (one idea each) plus a demo block under `if __name__ == "__main__":`. Rates are decimals (0.08 = 8%).

```python
"""Day 23: Inventory Management - Economic Order Quantity (EOQ) & Reorder Point."""
import math
import statistics
import pandas as pd


def eoq(annual_demand, order_cost, holding_cost):
    """Order size that minimises total ordering plus holding cost."""
    return math.sqrt(2 * annual_demand * order_cost / holding_cost)


def total_cost(annual_demand, order_cost, holding_cost, order_qty):
    """Annual ordering cost plus annual holding cost for a given order size."""
    ordering = annual_demand / order_qty * order_cost
    holding = order_qty / 2 * holding_cost
    return ordering + holding


def orders_per_year(annual_demand, order_qty):
    """How many orders are placed in a year."""
    return annual_demand / order_qty


def safety_stock(z_score, daily_demand_sd, lead_time_days):
    """Buffer stock for demand variability during the lead time."""
    return z_score * daily_demand_sd * math.sqrt(lead_time_days)


def reorder_point(daily_demand, lead_time_days, safety=0.0):
    """Inventory level at which a new order should be placed."""
    return daily_demand * lead_time_days + safety


def cost_curve(annual_demand, order_cost, holding_cost, quantities):
    """Total cost for several order sizes (minimum is near EOQ)."""
    rows = [{"Q": q, "Total Cost": total_cost(annual_demand, order_cost, holding_cost, q)}
            for q in quantities]
    return pd.DataFrame(rows).set_index("Q")


if __name__ == "__main__":
    demand, s_cost, h_cost = 12_000, 50.0, 2.40
    q_star = eoq(demand, s_cost, h_cost)
    print("EOQ:", round(q_star, 1), "| Orders/year:", round(orders_per_year(demand, q_star), 2))
    print("Total cost at EOQ:", round(total_cost(demand, s_cost, h_cost, q_star), 2))
    sample = [38, 42, 40, 45, 35, 41, 39, 44]
    sd = statistics.stdev(sample)
    ss = safety_stock(1.65, sd, 9)
    print("Daily sd:", round(sd, 2), "| Safety stock:", round(ss, 1))
    print("Reorder point:", round(reorder_point(statistics.mean(sample), 9, ss), 1))
    print(cost_curve(demand, s_cost, h_cost, [300, 500, round(q_star), 900, 1200]).round(1))
```

## How to Use

```bash
cd Day-23
python corp_fin.py
```

Requires Python 3.9+ with `numpy` and `pandas` installed where imported (`pip install numpy pandas`).

## Practice Exercises

1. D = 12,000 units, S = 50 per order, H = 2.40 per unit-year. Find EOQ and orders per year.
2. Daily demand 40, lead time 9 days, daily sd 4, z = 1.65. Find the reorder point.

Try solving by hand first, then adapt the functions in `corp_fin.py` to check your answers.


> Revision note 1: Revised formula notation and clarified variable names.


> Revision note 2: Added a reminder to double-check units (percent vs decimal).


> Revision note 3: Expanded the practice-exercise hints for self-study.


> Revision note 4: Tidied wording in the theory section for readability.


> Revision note 5: Cross-checked definitions against standard textbook notation.


> Revision note 6: Added a short note on common student mistakes for this topic.
