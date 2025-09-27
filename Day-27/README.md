# Day 27 — Basics of Derivatives — Forwards, Futures & Option Payoff Diagrams

**Date:** Saturday, September 27, 2025  
**Level:** Junior / Undergraduate Corporate Finance

## Learning Objectives

- Price forwards with cost of carry.
- Compute futures profit and loss.
- Build option payoff and profit tables, and check put-call parity.

## Theory

A **forward** is a private agreement to buy or sell at a set price on a future date; a **futures** contract is the exchange-traded, marked-to-market version. The no-arbitrage forward price is the spot price compounded at the cost of carry.

An **option** gives the right, not the obligation. A call pays $\max(S_T - K, 0)$, a put pays $\max(K - S_T, 0)$. Profit = payoff minus premium for buyers (reverse for sellers). **Put-call parity** links European call, put, stock and bond.

## Key Formulas

- Forward: $F_0 = S_0\,e^{(r-q)T}$
- Futures P&L (long) $= (F_{settle} - F_{entry}) \times size$
- Call payoff $= \max(S_T - K, 0)$, Put payoff $= \max(K - S_T, 0)$
- Parity: $C - P = S_0 - K e^{-rT}$

## Python Library Usage Examples

The standard library (`math`, `statistics`) and the scientific stack (`numpy`, `pandas`) appear throughout this course. Quick patterns for today's topic:

```python
import math
import numpy as np
import pandas as pd

s = np.arange(80, 121, 10)
print(np.maximum(s - 100, 0))                          # call payoff vectorised
print(math.exp(0.06 * 0.5))
print(pd.DataFrame({"S_T": s, "put": np.maximum(100 - s, 0)}).set_index("S_T"))
```

## Code Walkthrough (`corp_fin.py`)

The script is split into small, commented functions (one idea each) plus a demo block under `if __name__ == "__main__":`. Rates are decimals (0.08 = 8%).

```python
"""Day 27: Basics of Derivatives - Forwards, Futures & Option Payoff Diagrams."""
import math
import numpy as np
import pandas as pd


def forward_price(spot, rate, years, dividend_yield=0.0):
    """No-arbitrage forward price with continuous compounding."""
    return spot * math.exp((rate - dividend_yield) * years)


def futures_pnl(entry_price, settle_price, contract_size, long=True):
    """Gain or loss on a futures position."""
    move = settle_price - entry_price
    return (move if long else -move) * contract_size


def call_payoff(spot_at_expiry, strike):
    """Payoff of a call option to the holder (vectorised)."""
    return np.maximum(np.asarray(spot_at_expiry, dtype=float) - strike, 0.0)


def put_payoff(spot_at_expiry, strike):
    """Payoff of a put option to the holder (vectorised)."""
    return np.maximum(strike - np.asarray(spot_at_expiry, dtype=float), 0.0)


def put_call_parity_gap(call, put, spot, strike, rate, years):
    """Should be about zero for European options without dividends."""
    return call - put - (spot - strike * math.exp(-rate * years))


def payoff_table(spots, strike, call_premium, put_premium):
    """Profit of four basic positions across terminal prices."""
    table = pd.DataFrame({"Spot": spots})
    table["Long Call"] = call_payoff(spots, strike) - call_premium
    table["Short Call"] = -table["Long Call"]
    table["Long Put"] = put_payoff(spots, strike) - put_premium
    table["Protective Put"] = (spots - spots[0]) + table["Long Put"]
    return table.set_index("Spot")


if __name__ == "__main__":
    print("Forward price:", round(forward_price(100, 0.06, 0.5), 4))
    print("Long futures P&L:", futures_pnl(100, 104, 50), "| Short:", futures_pnl(100, 104, 50, False))
    spots = np.arange(80, 121, 10)
    print(payoff_table(spots, 100, 4.0, 3.0).round(2))
    print("Call breakeven:", 100 + 4.0, "| Put breakeven:", 100 - 3.0)
    print("Parity gap:", round(put_call_parity_gap(8.5, 3.0, 100, 100, 0.06, 0.5), 4))
```

## How to Use

```bash
cd Day-27
python corp_fin.py
```

Requires Python 3.9+ with `numpy` and `pandas` installed where imported (`pip install numpy pandas`).

## Practice Exercises

1. Spot 100, r = 6%, no dividends, T = 6 months. Compute the fair forward price.
2. Buy a call (K = 100) for a premium of 4. What is the breakeven and the maximum loss?

Try solving by hand first, then adapt the functions in `corp_fin.py` to check your answers.


> Revision note 1: Revised formula notation and clarified variable names.


> Revision note 2: Added a reminder to double-check units (percent vs decimal).


> Revision note 3: Expanded the practice-exercise hints for self-study.


> Revision note 4: Tidied wording in the theory section for readability.


> Revision note 5: Cross-checked definitions against standard textbook notation.
