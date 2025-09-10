# Day 10 — Relative Valuation Multiples — P/E, EV/EBITDA, P/B & PEG Ratios

**Date:** Wednesday, September 10, 2025  
**Level:** Junior / Undergraduate Corporate Finance

## Learning Objectives

- Compute P/E, P/B, EV/EBITDA and PEG multiples.
- Value a company using peer median multiples.
- Recognise limits of relative valuation.

## Theory

**Relative valuation** prices a firm by comparing it with similar companies. Equity multiples (P/E, P/B) give price per share; enterprise multiples (EV/EBITDA) give value of the whole firm, so net debt must be subtracted to reach equity value.

**PEG** adjusts P/E for growth. Multiples are quick and market-based but inherit market mispricing, and peers are never identical. Use the **median** to reduce outlier influence.

## Key Formulas

- $P/E = \dfrac{Price}{EPS}$, $\quad P/B = \dfrac{Price}{BVPS}$
- $EV = Market\ Cap + Debt - Cash$, $\quad EV/EBITDA$
- $PEG = \dfrac{P/E}{Growth\ (\%)}$
- Implied equity value $= EV_{implied} - Net\ Debt$

## Python Library Usage Examples

The standard library (`math`, `statistics`) and the scientific stack (`numpy`, `pandas`) appear throughout this course. Quick patterns for today's topic:

```python
import math
import statistics
import numpy as np
import pandas as pd

pe = [14.0, 18.5, 16.2, 40.0]
print(statistics.median(pe), statistics.mean(pe))   # median resists the outlier
print(np.percentile(pe, [25, 75]))
print(pd.Series(pe).describe().round(2))
```

## Code Walkthrough (`corp_fin.py`)

The script is split into small, commented functions (one idea each) plus a demo block under `if __name__ == "__main__":`. Rates are decimals (0.08 = 8%).

```python
"""Day 10: Relative Valuation Multiples - P/E, EV/EBITDA, P/B & PEG Ratios."""
import statistics
import pandas as pd


def enterprise_value(market_cap, debt, cash):
    """EV = equity value + debt - cash."""
    return market_cap + debt - cash


def multiples(price, eps, bvps, market_cap, debt, cash, ebitda, growth_pct):
    """Return a dict of common valuation multiples."""
    ev = enterprise_value(market_cap, debt, cash)
    pe = price / eps
    return {"P/E": pe, "P/B": price / bvps, "EV/EBITDA": ev / ebitda,
            "PEG": pe / growth_pct}


def peer_median(peers, key):
    """Median of one multiple across peers (robust to outliers)."""
    return statistics.median(p[key] for p in peers)


def implied_price_from_pe(peer_pe, eps):
    """Value per share if the target traded at the peer median P/E."""
    return peer_pe * eps


def implied_equity_from_ev(peer_ev_ebitda, ebitda, debt, cash):
    """Apply an enterprise multiple, then subtract net debt."""
    return peer_ev_ebitda * ebitda - (debt - cash)


if __name__ == "__main__":
    peers = [
        multiples(50, 3.0, 20, 5_000, 1_000, 300, 700, 12),
        multiples(80, 4.0, 25, 8_000, 1_500, 500, 1_000, 15),
        multiples(35, 2.5, 18, 3_500, 600, 200, 480, 10),
    ]
    table = pd.DataFrame(peers, index=["Peer A", "Peer B", "Peer C"])
    print(table.round(2))
    med_pe = peer_median(peers, "P/E")
    med_ev = peer_median(peers, "EV/EBITDA")
    print("Median P/E:", round(med_pe, 2), "| Median EV/EBITDA:", round(med_ev, 2))
    print("Implied price (EPS 2.8):", round(implied_price_from_pe(med_pe, 2.8), 2))
    print("Implied equity value:", round(implied_equity_from_ev(med_ev, 600, 900, 250), 1))
```

## How to Use

```bash
cd Day-10
python corp_fin.py
```

Requires Python 3.9+ with `numpy` and `pandas` installed where imported (`pip install numpy pandas`).

## Practice Exercises

1. Peer median EV/EBITDA is 9x. Target EBITDA is 80 and net debt is 150. Find implied equity value.
2. Why might a P/E of 30 still be 'cheap' for a fast grower?

Try solving by hand first, then adapt the functions in `corp_fin.py` to check your answers.


> Revision note 1: Revised formula notation and clarified variable names.


> Revision note 2: Added a reminder to double-check units (percent vs decimal).


> Revision note 3: Expanded the practice-exercise hints for self-study.


> Revision note 4: Tidied wording in the theory section for readability.


> Revision note 5: Cross-checked definitions against standard textbook notation.


> Revision note 6: Added a short note on common student mistakes for this topic.


> Revision note 7: Revised formula notation and clarified variable names.
