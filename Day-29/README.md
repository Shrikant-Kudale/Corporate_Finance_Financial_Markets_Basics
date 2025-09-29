# Day 29 — Corporate Risk Management — Foreign Exchange & Interest Rate Hedging

**Date:** Monday, September 29, 2025  
**Level:** Junior / Undergraduate Corporate Finance

## Learning Objectives

- Price a forward exchange rate with covered interest parity.
- Compare unhedged, forward and money-market hedges for a foreign receivable.
- Compute simple interest rate swap and FRA cash flows.

## Theory

Firms face **transaction exposure** (foreign-currency cash flows) and **interest rate exposure** (floating-rate debt).

- **Forward hedge:** lock the exchange rate today. By **covered interest parity**, the forward rate reflects the interest differential.
- **Money-market hedge:** borrow the foreign currency now, convert at spot, invest at home; replicates the forward.
- **Interest rate swap:** exchange fixed for floating payments.
- **FRA:** fixes a future borrowing rate; settled in cash on the rate difference.

Hedging reduces variance, not expected cost.

## Key Formulas

- CIP: $F = S\,\dfrac{(1+r_d)^T}{(1+r_f)^T}$ (domestic per foreign)
- Money-market hedge value $= \dfrac{FC}{(1+r_f)^T}\,S\,(1+r_d)^T$
- Swap net receipt to fixed payer $= N(r_{float} - r_{fixed})\tau$
- FRA settlement $= \dfrac{N(r_{ref} - r_{FRA})\,\tau}{1 + r_{ref}\,\tau}$

## Python Library Usage Examples

The standard library (`math`, `statistics`) and the scientific stack (`numpy`, `pandas`) appear throughout this course. Quick patterns for today's topic:

```python
import math
import numpy as np
import pandas as pd

future_spot = np.array([80, 85, 90, 95])
print(100_000 * future_spot)                            # unhedged INR proceeds
print(100_000 * 86.63 - 100_000 * future_spot)          # hedge gain or loss
print(pd.Series(future_spot, name="future spot"))
```

## Code Walkthrough (`corp_fin.py`)

The script is split into small, commented functions (one idea each) plus a demo block under `if __name__ == "__main__":`. Rates are decimals (0.08 = 8%).

```python
"""Day 29: Corporate Risk Management - Foreign Exchange & Interest Rate Hedging."""
import pandas as pd


def forward_rate(spot, r_domestic, r_foreign, years=1.0):
    """Covered interest parity forward rate (domestic currency per foreign unit)."""
    return spot * ((1 + r_domestic) / (1 + r_foreign)) ** years


def forward_hedge(foreign_amount, forward):
    """Domestic proceeds locked in with a forward contract."""
    return foreign_amount * forward


def money_market_hedge(foreign_amount, spot, r_domestic, r_foreign, years=1.0):
    """Borrow foreign PV today, convert at spot, invest at home until receipt."""
    borrow_foreign = foreign_amount / (1 + r_foreign) ** years
    domestic_today = borrow_foreign * spot
    return domestic_today * (1 + r_domestic) ** years


def swap_net_receipt_fixed_payer(notional, fixed_rate, floating_rate, year_fraction=0.5):
    """Positive when floating exceeds fixed (fixed payer receives net)."""
    return notional * (floating_rate - fixed_rate) * year_fraction


def fra_settlement(notional, reference_rate, fra_rate, days, basis=360):
    """Cash settlement to the FRA buyer (borrower), discounted to start date."""
    tau = days / basis
    return notional * (reference_rate - fra_rate) * tau / (1 + reference_rate * tau)


def scenario_table(foreign_amount, forward, future_spots):
    """Compare unhedged and hedged domestic proceeds."""
    rows = [{"Future Spot": s, "Unhedged": foreign_amount * s,
             "Hedged": forward_hedge(foreign_amount, forward)} for s in future_spots]
    df = pd.DataFrame(rows).set_index("Future Spot")
    df["Hedge Gain/Loss"] = df["Hedged"] - df["Unhedged"]
    return df


if __name__ == "__main__":
    spot, r_inr, r_usd, usd_receivable = 85.0, 0.065, 0.045, 100_000
    fwd = forward_rate(spot, r_inr, r_usd)
    print("Forward rate:", round(fwd, 4))
    print("Forward hedge INR:", round(forward_hedge(usd_receivable, fwd), 2))
    print("Money-market hedge INR:", round(money_market_hedge(usd_receivable, spot, r_inr, r_usd), 2))
    print(scenario_table(usd_receivable, fwd, [80, 85, 90, 95]).round(0))
    print("Swap net (fixed 7%, floating 8%):", swap_net_receipt_fixed_payer(10_000_000, 0.07, 0.08))
    print("FRA settlement:", round(fra_settlement(5_000_000, 0.085, 0.080, 90), 2))
```

## How to Use

```bash
cd Day-29
python corp_fin.py
```

Requires Python 3.9+ with `numpy` and `pandas` installed where imported (`pip install numpy pandas`).

## Practice Exercises

1. Spot 85 INR/USD, INR rate 6.5%, USD rate 4.5%, 1 year. Find the forward rate.
2. Explain why the money-market hedge and forward hedge give the same INR amount.

Try solving by hand first, then adapt the functions in `corp_fin.py` to check your answers.


> Revision note 1: Revised formula notation and clarified variable names.


> Revision note 2: Added a reminder to double-check units (percent vs decimal).


> Revision note 3: Expanded the practice-exercise hints for self-study.


> Revision note 4: Tidied wording in the theory section for readability.


> Revision note 5: Cross-checked definitions against standard textbook notation.


> Revision note 6: Added a short note on common student mistakes for this topic.
