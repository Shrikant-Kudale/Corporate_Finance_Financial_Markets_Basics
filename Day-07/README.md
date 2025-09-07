# Day 07 — Bond Fundamentals — Coupon Rate, Par Value, Discount/Premium Pricing

**Date:** Sunday, September 07, 2025  
**Level:** Junior / Undergraduate Corporate Finance

## Learning Objectives

- Define face value, coupon rate and maturity.
- Price a bond as the present value of its cash flows.
- Explain premium, par and discount pricing.

## Theory

A **bond** pays periodic coupons and returns face (par) value at maturity. Its price is the present value of those cash flows at the market yield.

- Coupon rate **>** market yield → bond trades at a **premium**.
- Coupon rate **=** market yield → trades at **par**.
- Coupon rate **<** market yield → trades at a **discount**.

Prices and yields move in opposite directions.

## Key Formulas

- $P = \sum_{t=1}^{n} \dfrac{C}{(1+y)^t} + \dfrac{F}{(1+y)^n}$
- Annuity form: $P = C \cdot \dfrac{1-(1+y)^{-n}}{y} + \dfrac{F}{(1+y)^n}$
- Zero-coupon: $P = \dfrac{F}{(1+y)^n}$

## Python Library Usage Examples

The standard library (`math`, `statistics`) and the scientific stack (`numpy`, `pandas`) appear throughout this course. Quick patterns for today's topic:

```python
import math
import numpy as np
import pandas as pd

yields = np.arange(0.04, 0.121, 0.02)
print(np.round(yields, 3))
print(math.exp(-0.05 * 3))                       # continuous discount factor
print(pd.Series(yields).map(lambda y: round(1000 / (1 + y) ** 5, 2)))
```

## Code Walkthrough (`corp_fin.py`)

The script is split into small, commented functions (one idea each) plus a demo block under `if __name__ == "__main__":`. Rates are decimals (0.08 = 8%).

```python
"""Day 07: Bond Fundamentals - Coupon Rate, Par Value, Discount/Premium Pricing."""
import numpy as np
import pandas as pd


def bond_price(face, coupon_rate, ytm, years, freq=1):
    """Present value of coupons plus principal (rates as decimals)."""
    n = int(years * freq)                     # number of coupon periods
    coupon = face * coupon_rate / freq
    y = ytm / freq
    if y == 0:
        return coupon * n + face
    pv_coupons = coupon * (1 - (1 + y) ** -n) / y
    pv_face = face / (1 + y) ** n
    return pv_coupons + pv_face


def zero_coupon_price(face, ytm, years):
    """A zero-coupon bond only repays face value at maturity."""
    return face / (1 + ytm) ** years


def pricing_status(price, face, tol=1e-6):
    """Classify the bond relative to par."""
    if abs(price - face) < tol:
        return "par"
    return "premium" if price > face else "discount"


def price_yield_table(face, coupon_rate, years, yields, freq=1):
    """Show the inverse price/yield relationship."""
    rows = []
    for y in yields:
        p = bond_price(face, coupon_rate, y, years, freq)
        rows.append({"YTM": round(float(y), 4), "Price": round(p, 2),
                     "Status": pricing_status(p, face)})
    return pd.DataFrame(rows)


if __name__ == "__main__":
    p = bond_price(1000, 0.08, 0.10, 5)
    print("Annual 8% bond at 10% yield:", round(p, 2), pricing_status(p, 1000))
    ps = bond_price(1000, 0.08, 0.10, 5, freq=2)
    print("Semiannual version:", round(ps, 2))
    print("Zero-coupon (5y, 10%):", round(zero_coupon_price(1000, 0.10, 5), 2))
    print(price_yield_table(1000, 0.08, 5, np.arange(0.04, 0.121, 0.02)))
```

## How to Use

```bash
cd Day-07
python corp_fin.py
```

Requires Python 3.9+ with `numpy` and `pandas` installed where imported (`pip install numpy pandas`).

## Practice Exercises

1. Price a 5-year, 8% annual-coupon bond with face 1,000 at a 10% yield.
2. Is it a premium or discount bond? What happens to its price if yields fall to 6%?

Try solving by hand first, then adapt the functions in `corp_fin.py` to check your answers.


> Revision note 1: Revised formula notation and clarified variable names.


> Revision note 2: Added a reminder to double-check units (percent vs decimal).


> Revision note 3: Expanded the practice-exercise hints for self-study.


> Revision note 4: Tidied wording in the theory section for readability.


> Revision note 5: Cross-checked definitions against standard textbook notation.


> Revision note 6: Added a short note on common student mistakes for this topic.
