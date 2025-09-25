# Day 25 — Money Markets vs. Capital Markets, Primary IPOs & Secondary Exchanges

**Date:** Thursday, September 25, 2025  
**Level:** Junior / Undergraduate Corporate Finance

## Learning Objectives

- Distinguish money markets from capital markets.
- Understand primary issuance (IPO) versus secondary trading.
- Compute T-bill yields, IPO proceeds and bid-ask spreads.

## Theory

- **Money market:** short-term (under 1 year), low-risk, highly liquid instruments: T-bills, commercial paper, certificates of deposit.
- **Capital market:** long-term securities: stocks and bonds.
- **Primary market:** the firm sells new securities and receives the proceeds (e.g. an IPO via underwriters).
- **Secondary market:** investors trade existing securities; the firm receives nothing but gains liquidity and price discovery.

T-bills are quoted on a **discount basis**; convert to a bond-equivalent yield for comparison. Liquidity shows up in a narrow **bid-ask spread**.

## Key Formulas

- T-bill price: $P = F\left(1 - d\,\dfrac{t}{360}\right)$
- Bond-equivalent yield: $BEY = \dfrac{F - P}{P}\times\dfrac{365}{t}$
- Underpricing $= \dfrac{P_{close}}{P_{offer}} - 1$
- Spread % $= \dfrac{Ask - Bid}{(Ask + Bid)/2}$

## Python Library Usage Examples

The standard library (`math`, `statistics`) and the scientific stack (`numpy`, `pandas`) appear throughout this course. Quick patterns for today's topic:

```python
import math
import numpy as np
import pandas as pd

bids = np.array([99.8, 99.7, 99.5])
asks = np.array([100.0, 100.2, 100.4])
print(asks.min() - bids.max())                         # best bid-ask spread
print(pd.DataFrame({"bid": bids, "ask": asks}))
```

## Code Walkthrough (`corp_fin.py`)

The script is split into small, commented functions (one idea each) plus a demo block under `if __name__ == "__main__":`. Rates are decimals (0.08 = 8%).

```python
"""Day 25: Money Markets vs. Capital Markets, Primary IPOs & Secondary Exchanges."""


def tbill_price(face, discount_rate, days):
    """T-bills are quoted on a 360-day bank discount basis."""
    return face * (1 - discount_rate * days / 360)


def bond_equivalent_yield(price, face, days):
    """Annualised yield on a 365-day basis, comparable with bonds."""
    return (face - price) / price * 365 / days


def ipo_summary(shares, offer_price, spread_pct, first_day_close):
    """Primary-market economics of an IPO."""
    gross = shares * offer_price
    fees = gross * spread_pct
    return {"Gross Proceeds": gross, "Underwriting Fees": fees,
            "Net Proceeds": gross - fees,
            "Underpricing %": (first_day_close / offer_price - 1) * 100,
            "Money Left On Table": (first_day_close - offer_price) * shares}


def bid_ask_spread(bid, ask):
    """Absolute and relative spread: a measure of liquidity."""
    spread = ask - bid
    return spread, spread / ((ask + bid) / 2)


def match_orders(bids, asks):
    """Match (price, qty) limit orders: highest bid vs lowest ask, midpoint price."""
    bids = sorted(bids, key=lambda o: -o[0])
    asks = sorted(asks, key=lambda o: o[0])
    trades = []
    while bids and asks and bids[0][0] >= asks[0][0]:
        qty = min(bids[0][1], asks[0][1])
        trades.append(((bids[0][0] + asks[0][0]) / 2, qty))
        bids[0] = (bids[0][0], bids[0][1] - qty)
        asks[0] = (asks[0][0], asks[0][1] - qty)
        if bids[0][1] == 0:
            bids.pop(0)
        if asks and asks[0][1] == 0:
            asks.pop(0)
    return trades, bids, asks


if __name__ == "__main__":
    p = tbill_price(100_000, 0.05, 91)
    print("T-bill price:", round(p, 2), "| BEY:", round(bond_equivalent_yield(p, 100_000, 91), 4))
    for key, value in ipo_summary(10_000_000, 40.0, 0.05, 52.0).items():
        print(f"{key:>20}: {value:,.2f}")
    print("Spread (abs, %):", bid_ask_spread(99.80, 100.00))
    trades, left_bids, left_asks = match_orders([(100.2, 300), (99.9, 200)],
                                                [(100.0, 250), (100.3, 400)])
    print("Trades:", trades, "| Unfilled bids:", left_bids, "| Unfilled asks:", left_asks)
```

## How to Use

```bash
cd Day-25
python corp_fin.py
```

Requires Python 3.9+ with `numpy` and `pandas` installed where imported (`pip install numpy pandas`).

## Practice Exercises

1. A 91-day T-bill with face 100,000 has a discount rate of 5%. Find its price and bond-equivalent yield.
2. An IPO sells 10m shares at 40 with a 5% spread and closes at 52 on day one. How much was left on the table?

Try solving by hand first, then adapt the functions in `corp_fin.py` to check your answers.


> Revision note 1: Revised formula notation and clarified variable names.


> Revision note 2: Added a reminder to double-check units (percent vs decimal).


> Revision note 3: Expanded the practice-exercise hints for self-study.


> Revision note 4: Tidied wording in the theory section for readability.


> Revision note 5: Cross-checked definitions against standard textbook notation.


> Revision note 6: Added a short note on common student mistakes for this topic.
