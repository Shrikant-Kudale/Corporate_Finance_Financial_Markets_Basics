# Day 04 — Profitability & Efficiency Ratios — ROE, ROA, Asset Turnover & DuPont Decomposition

**Date:** Thursday, September 04, 2025  
**Level:** Junior / Undergraduate Corporate Finance

## Learning Objectives

- Compute ROE, ROA and asset turnover.
- Decompose ROE with the 3-step and 5-step DuPont identities.
- Diagnose whether ROE is driven by margin, efficiency or leverage.

## Theory

Profitability ratios measure returns relative to sales or capital; efficiency ratios show how well assets generate sales.

The **DuPont** identity splits ROE into **profitability** (net margin), **efficiency** (asset turnover) and **leverage** (equity multiplier). Two firms with the same ROE can have very different risk: one may be efficient, the other simply highly levered. The 5-step version also separates tax burden and interest burden.

## Key Formulas

- $ROA = \dfrac{NI}{Assets}$, $\quad ROE = \dfrac{NI}{Equity}$
- $ROE = \dfrac{NI}{Sales} \times \dfrac{Sales}{Assets} \times \dfrac{Assets}{Equity}$
- 5-step: $ROE = \dfrac{NI}{EBT} \times \dfrac{EBT}{EBIT} \times \dfrac{EBIT}{Sales} \times \dfrac{Sales}{Assets} \times \dfrac{Assets}{Equity}$

## Python Library Usage Examples

The standard library (`math`, `statistics`) and the scientific stack (`numpy`, `pandas`) appear throughout this course. Quick patterns for today's topic:

```python
import math
import numpy as np
import pandas as pd

factors = np.array([0.08, 1.5, 2.0])
print(np.prod(factors))                       # ROE as product of DuPont factors
print(math.isclose(np.prod(factors), 0.24))
print(pd.Series(factors, index=["margin", "turnover", "multiplier"]))
```

## Code Walkthrough (`corp_fin.py`)

The script is split into small, commented functions (one idea each) plus a demo block under `if __name__ == "__main__":`. Rates are decimals (0.08 = 8%).

```python
"""Day 04: Profitability & Efficiency Ratios - ROE, ROA, Asset Turnover & DuPont."""
import pandas as pd


def basic_ratios(net_income, sales, assets, equity):
    """Core profitability and efficiency measures."""
    return {"Net Margin": net_income / sales,
            "ROA": net_income / assets,
            "ROE": net_income / equity,
            "Asset Turnover": sales / assets}


def dupont_3(net_income, sales, assets, equity):
    """ROE = margin x turnover x equity multiplier."""
    margin = net_income / sales
    turnover = sales / assets
    multiplier = assets / equity
    return {"Net Margin": margin, "Asset Turnover": turnover,
            "Equity Multiplier": multiplier, "ROE": margin * turnover * multiplier}


def dupont_5(net_income, ebt, ebit, sales, assets, equity):
    """Extended DuPont separating tax and interest burdens."""
    tax_burden = net_income / ebt            # share of pre-tax profit kept after tax
    interest_burden = ebt / ebit             # share of EBIT left after interest
    ebit_margin = ebit / sales
    turnover = sales / assets
    multiplier = assets / equity
    roe = tax_burden * interest_burden * ebit_margin * turnover * multiplier
    return {"Tax Burden": tax_burden, "Interest Burden": interest_burden,
            "EBIT Margin": ebit_margin, "Asset Turnover": turnover,
            "Equity Multiplier": multiplier, "ROE": roe}


def main_driver(d):
    """Name the DuPont factor that looks strongest relative to simple benchmarks."""
    if d["Equity Multiplier"] > 2.5:
        return "leverage-driven"
    return "margin-driven" if d["Net Margin"] > 0.10 else "efficiency-driven"


if __name__ == "__main__":
    print(pd.Series(basic_ratios(60, 750, 500, 250)).round(4))
    d3 = dupont_3(60, 750, 500, 250)
    print(pd.Series(d3).round(4))
    print("Driver:", main_driver(d3))
    d5 = dupont_5(60, 80, 100, 750, 500, 250)
    print(pd.Series(d5).round(4))
```

## How to Use

```bash
cd Day-04
python corp_fin.py
```

Requires Python 3.9+ with `numpy` and `pandas` installed where imported (`pip install numpy pandas`).

## Practice Exercises

1. NI = 60, Sales = 750, Assets = 500, Equity = 250. Compute the 3-step DuPont ROE.
2. Firm X has ROE 20% via leverage, Firm Y has ROE 20% via margin. Which is riskier and why?

Try solving by hand first, then adapt the functions in `corp_fin.py` to check your answers.


> Revision note 1: Revised formula notation and clarified variable names.


> Revision note 2: Added a reminder to double-check units (percent vs decimal).


> Revision note 3: Expanded the practice-exercise hints for self-study.


> Revision note 4: Tidied wording in the theory section for readability.


> Revision note 5: Cross-checked definitions against standard textbook notation.


> Revision note 6: Added a short note on common student mistakes for this topic.
