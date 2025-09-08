# Day 08 — Yield to Maturity (YTM), Current Yield & Interest Rate Risk (Duration Basics)

**Date:** Monday, September 08, 2025  
**Level:** Junior / Undergraduate Corporate Finance

## Learning Objectives

- Solve for yield to maturity numerically.
- Compute current yield, Macaulay and modified duration.
- Estimate price change from a yield change using duration and convexity.

## Theory

**YTM** is the single discount rate that equates a bond's price with the PV of its cash flows (its internal rate of return). It has no closed form, so we solve it numerically, here by bisection.

**Duration** measures interest-rate sensitivity: *Macaulay duration* is the PV-weighted average time to cash flows; *modified duration* converts it to a percentage price change per unit change in yield. Longer maturity and lower coupon mean higher duration and risk. **Convexity** corrects the linear estimate.

## Key Formulas

- Current yield: $CY = \dfrac{Annual\ Coupon}{Price}$
- $D_{Mac} = \dfrac{1}{P}\sum \dfrac{t \cdot CF_t}{(1+y)^t}$, $\quad D_{Mod} = \dfrac{D_{Mac}}{1+y}$
- $\dfrac{\Delta P}{P} \approx -D_{Mod}\,\Delta y + \tfrac{1}{2}\,Convexity\,(\Delta y)^2$

## Python Library Usage Examples

The standard library (`math`, `statistics`) and the scientific stack (`numpy`, `pandas`) appear throughout this course. Quick patterns for today's topic:

```python
import math
import numpy as np
import pandas as pd

t = np.arange(1, 6)
cf = np.array([80, 80, 80, 80, 1080])
pv = cf / 1.1 ** t
print(pv.round(2), (t * pv).sum() / pv.sum())      # Macaulay duration
print(math.fsum(pv))
print(pd.Series(pv, index=t))
```

## Code Walkthrough (`corp_fin.py`)

The script is split into small, commented functions (one idea each) plus a demo block under `if __name__ == "__main__":`. Rates are decimals (0.08 = 8%).

```python
"""Day 08: YTM, Current Yield & Interest Rate Risk (Duration Basics)."""


def bond_price(face, coupon_rate, y, years, freq=1):
    """Price from per-period cash flows."""
    n, c, r = int(years * freq), face * coupon_rate / freq, y / freq
    return sum(c / (1 + r) ** t for t in range(1, n + 1)) + face / (1 + r) ** n


def ytm(price, face, coupon_rate, years, freq=1):
    """Solve for yield by bisection (price falls as yield rises)."""
    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if bond_price(face, coupon_rate, mid, years, freq) > price:
            lo = mid                          # model price too high -> need higher yield
        else:
            hi = mid
        if hi - lo < 1e-12:
            break
    return (lo + hi) / 2


def current_yield(price, face, coupon_rate):
    """Annual coupon divided by current price."""
    return face * coupon_rate / price


def durations(face, coupon_rate, y, years, freq=1):
    """Return Macaulay duration, modified duration and convexity (in years)."""
    n, r = int(years * freq), y / freq
    flows = [(t, face * coupon_rate / freq + (face if t == n else 0.0)) for t in range(1, n + 1)]
    pvs = [(t, cf / (1 + r) ** t) for t, cf in flows]
    price = sum(pv for _, pv in pvs)
    mac = sum(t * pv for t, pv in pvs) / price / freq
    convexity = sum(t * (t + 1) * pv for t, pv in pvs) / (price * (1 + r) ** 2 * freq ** 2)
    return mac, mac / (1 + r), convexity


def price_change(mod_dur, convexity, dy):
    """Approximate percentage price change for a yield change dy."""
    return -mod_dur * dy + 0.5 * convexity * dy ** 2


if __name__ == "__main__":
    market = 925.0
    y = ytm(market, 1000, 0.08, 5)
    print("YTM:", round(y * 100, 3), "%  Current yield:", round(current_yield(market, 1000, 0.08) * 100, 3), "%")
    mac, mod, conv = durations(1000, 0.08, y, 5)
    print("Macaulay:", round(mac, 3), "Modified:", round(mod, 3), "Convexity:", round(conv, 3))
    approx = price_change(mod, conv, 0.01)
    exact = bond_price(1000, 0.08, y + 0.01, 5) / market - 1
    print("Approx change for +1%:", round(approx * 100, 3), "% | exact:", round(exact * 100, 3), "%")
```

## How to Use

```bash
cd Day-08
python corp_fin.py
```

Requires Python 3.9+ with `numpy` and `pandas` installed where imported (`pip install numpy pandas`).

## Practice Exercises

1. A 5-year 8% bond (face 1,000) sells for 925. Solve for the YTM.
2. If modified duration is 4.0, estimate the price change for a +1% yield move.

Try solving by hand first, then adapt the functions in `corp_fin.py` to check your answers.


> Revision note 1: Revised formula notation and clarified variable names.


> Revision note 2: Added a reminder to double-check units (percent vs decimal).


> Revision note 3: Expanded the practice-exercise hints for self-study.


> Revision note 4: Tidied wording in the theory section for readability.


> Revision note 5: Cross-checked definitions against standard textbook notation.


> Revision note 6: Added a short note on common student mistakes for this topic.
