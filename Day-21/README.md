# Day 21 — Dividend Policy — Payout Ratios, Stock Splits, Buybacks & Clientele Effect

**Date:** Sunday, September 21, 2025  
**Level:** Junior / Undergraduate Corporate Finance

## Learning Objectives

- Compute payout, retention and dividend per share.
- Explain stock splits and share buybacks.
- Describe the clientele effect and tax-based preferences.

## Theory

**Dividend policy** decides how much profit is paid out versus reinvested. In a perfect market (Miller-Modigliani) payout policy is irrelevant; in practice taxes, signalling, and investor preferences matter.

- **Stock split:** more shares, lower price; no change in total value.
- **Buyback:** cash returned by repurchasing shares; EPS rises because fewer shares remain.
- **Clientele effect:** investors sort into firms whose payout suits their tax bracket and income needs.

## Key Formulas

- $Payout = \dfrac{Dividends}{Net\ Income}$, $\quad Retention = 1 - Payout$
- $DPS = \dfrac{Total\ Dividends}{Shares}$
- Split: $Shares' = Shares \times k$, $\; P' = P / k$
- Buyback: $Shares' = Shares - \dfrac{Cash}{Price}$, $\; EPS' = \dfrac{NI}{Shares'}$

## Python Library Usage Examples

The standard library (`math`, `statistics`) and the scientific stack (`numpy`, `pandas`) appear throughout this course. Quick patterns for today's topic:

```python
import numpy as np
import pandas as pd

payout = np.array([0.30, 0.45, 0.60])
print(1 - payout)                                  # retention ratios
print(pd.Series(payout, index=[2024, 2025, 2026]).pct_change())
```

## Code Walkthrough (`corp_fin.py`)

The script is split into small, commented functions (one idea each) plus a demo block under `if __name__ == "__main__":`. Rates are decimals (0.08 = 8%).

```python
"""Day 21: Dividend Policy - Payout Ratios, Stock Splits, Buybacks & Clientele Effect."""


def payout_ratio(dividends, net_income):
    """Share of earnings paid out as dividends."""
    return dividends / net_income


def retention_ratio(dividends, net_income):
    """Share of earnings reinvested in the business."""
    return 1 - payout_ratio(dividends, net_income)


def dividend_per_share(total_dividends, shares):
    """Cash dividend received by each share."""
    return total_dividends / shares


def stock_split(shares, price, ratio):
    """A k-for-1 split multiplies shares by k and divides price by k."""
    return shares * ratio, price / ratio


def buyback(net_income, shares, price, cash_spent):
    """EPS effect of repurchasing shares at the market price."""
    repurchased = cash_spent / price
    new_shares = shares - repurchased
    return {"Repurchased": repurchased, "New Shares": new_shares,
            "EPS Before": net_income / shares, "EPS After": net_income / new_shares}


def after_tax_receipt(cash_return, tax_rate):
    """What an investor keeps from a dividend or capital gain."""
    return cash_return * (1 - tax_rate)


def preferred_policy(dividend_tax, capital_gains_tax):
    """Clientele logic: investors prefer the lower-taxed way of receiving cash."""
    if dividend_tax < capital_gains_tax:
        return "prefers dividends"
    return "prefers buybacks / retention" if dividend_tax > capital_gains_tax else "indifferent"


if __name__ == "__main__":
    ni, divs, shares = 200e6, 80e6, 50e6
    print("Payout:", payout_ratio(divs, ni), "Retention:", retention_ratio(divs, ni))
    print("DPS:", dividend_per_share(divs, shares))
    print("3-for-1 split:", stock_split(10e6, 150.0, 3))
    for key, value in buyback(ni, shares, 100.0, 100e6).items():
        print(f"{key:>11}: {value:,.2f}")
    print("Investor A (dividend tax 35%, gains 15%):", preferred_policy(0.35, 0.15))
    print("Investor B (dividend tax 0%, gains 15%): ", preferred_policy(0.0, 0.15))
    print("After-tax on 1,000 dividend at 35%:", after_tax_receipt(1000, 0.35))
```

## How to Use

```bash
cd Day-21
python corp_fin.py
```

Requires Python 3.9+ with `numpy` and `pandas` installed where imported (`pip install numpy pandas`).

## Practice Exercises

1. NI = 200m, dividends = 80m, 50m shares. Compute payout, retention and DPS.
2. A 3-for-1 split occurs at a price of 150 with 10m shares. Find the new price and shares.

Try solving by hand first, then adapt the functions in `corp_fin.py` to check your answers.


> Revision note 1: Revised formula notation and clarified variable names.


> Revision note 2: Added a reminder to double-check units (percent vs decimal).


> Revision note 3: Expanded the practice-exercise hints for self-study.


> Revision note 4: Tidied wording in the theory section for readability.


> Revision note 5: Cross-checked definitions against standard textbook notation.


> Revision note 6: Added a short note on common student mistakes for this topic.


> Revision note 7: Revised formula notation and clarified variable names.
