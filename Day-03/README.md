# Day 03 — Liquidity & Solvency Ratios — Current, Quick, Debt-to-Equity & Interest Coverage

**Date:** Wednesday, September 03, 2025  
**Level:** Junior / Undergraduate Corporate Finance

## Learning Objectives

- Compute current, quick and cash ratios to judge short-term liquidity.
- Compute debt-to-equity, debt ratio and interest coverage for solvency.
- Interpret ratios against rules of thumb and peers.

## Theory

**Liquidity** is the ability to meet obligations due within a year. **Solvency** is the ability to meet long-term obligations and survive.

Rules of thumb (industry dependent): current ratio around 1.5-2, quick ratio above 1, interest coverage above 3. High leverage raises both return and bankruptcy risk. Always compare against industry peers and the firm's own history.

## Key Formulas

- $Current = \dfrac{CA}{CL}$, $\quad Quick = \dfrac{Cash + AR}{CL}$
- $D/E = \dfrac{Total\ Debt}{Total\ Equity}$
- $Interest\ Coverage = \dfrac{EBIT}{Interest}$

## Python Library Usage Examples

The standard library (`math`, `statistics`) and the scientific stack (`numpy`, `pandas`) appear throughout this course. Quick patterns for today's topic:

```python
import numpy as np
import pandas as pd
import statistics

ratios = pd.DataFrame({"A": [1.8, 1.1], "B": [0.9, 0.5]}, index=["Current", "Quick"])
print(ratios.round(2))
print(statistics.median([1.8, 0.9, 1.4]))      # peer median
print(np.where(ratios.loc["Current"] < 1, "weak", "ok"))
```

## Code Walkthrough (`corp_fin.py`)

The script is split into small, commented functions (one idea each) plus a demo block under `if __name__ == "__main__":`. Rates are decimals (0.08 = 8%).

```python
"""Day 03: Liquidity & Solvency Ratios - Current, Quick, Debt-to-Equity & Interest Coverage."""
import pandas as pd


def liquidity_ratios(cash, receivables, inventory, current_liabilities):
    """Short-term ability to pay bills."""
    current_assets = cash + receivables + inventory
    return {"Current": current_assets / current_liabilities,
            "Quick": (cash + receivables) / current_liabilities,   # excludes inventory
            "Cash": cash / current_liabilities}


def solvency_ratios(total_debt, total_equity, total_assets, ebit, interest):
    """Long-term leverage and ability to service debt."""
    return {"Debt/Equity": total_debt / total_equity,
            "Debt Ratio": total_debt / total_assets,
            "Equity Multiplier": total_assets / total_equity,
            "Interest Coverage": ebit / interest}


def interpret(ratios):
    """Return plain-English flags using common rules of thumb."""
    notes = []
    if ratios["Current"] < 1.0:
        notes.append("Current ratio below 1: possible liquidity strain")
    if ratios["Quick"] < 1.0:
        notes.append("Quick ratio below 1: relies on inventory to pay bills")
    if ratios["Interest Coverage"] < 3.0:
        notes.append("Interest coverage below 3: thin safety margin")
    if ratios["Debt/Equity"] > 2.0:
        notes.append("High leverage: debt is more than twice equity")
    return notes or ["No red flags under these simple rules"]


def analyze(name, firm):
    """Combine both ratio groups for one firm into a Series."""
    out = liquidity_ratios(firm["cash"], firm["ar"], firm["inv"], firm["cl"])
    out.update(solvency_ratios(firm["debt"], firm["equity"], firm["assets"],
                               firm["ebit"], firm["interest"]))
    return pd.Series(out, name=name)


if __name__ == "__main__":
    firms = {
        "SteadyCo": dict(cash=80, ar=120, inv=100, cl=150, debt=300, equity=400,
                         assets=700, ebit=120, interest=25),
        "StretchCo": dict(cash=20, ar=60, inv=140, cl=220, debt=700, equity=250,
                          assets=950, ebit=70, interest=45),
    }
    table = pd.DataFrame([analyze(n, f) for n, f in firms.items()])
    print(table.round(2).T)
    for name in table.index:
        print(name, "->", "; ".join(interpret(table.loc[name])))
```

## How to Use

```bash
cd Day-03
python corp_fin.py
```

Requires Python 3.9+ with `numpy` and `pandas` installed where imported (`pip install numpy pandas`).

## Practice Exercises

1. CA = 500, Inventory = 200, CL = 250. Compute the current and quick ratios.
2. EBIT = 90, interest = 30. What does the coverage ratio tell a lender?

Try solving by hand first, then adapt the functions in `corp_fin.py` to check your answers.


> Revision note 1: Revised formula notation and clarified variable names.


> Revision note 2: Added a reminder to double-check units (percent vs decimal).


> Revision note 3: Expanded the practice-exercise hints for self-study.


> Revision note 4: Tidied wording in the theory section for readability.


> Revision note 5: Cross-checked definitions against standard textbook notation.
