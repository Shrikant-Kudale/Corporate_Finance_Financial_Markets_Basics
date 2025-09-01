# Day 01 — Goals of Corporate Finance, Agency Problem & Corporate Governance

**Date:** Monday, September 01, 2025  
**Level:** Junior / Undergraduate Corporate Finance

## Learning Objectives

- State the goal of corporate finance as maximising shareholder (owner) wealth.
- Explain the principal-agent problem and the costs it creates.
- Describe governance mechanisms that align managers with owners.

## Theory

Corporate finance answers three questions: **what to invest in** (capital budgeting), **how to pay for it** (capital structure) and **how to manage day-to-day cash** (working capital). The guiding goal is to maximise the value of the owners' stake, i.e. the market value per share, rather than short-term profit.

**Agency problem.** Shareholders (principals) hire managers (agents). Managers may prefer perks, empire building or low-risk strategies. The value lost from this misalignment is the *agency cost* (monitoring costs + bonding costs + residual loss).

**Governance tools:** independent boards, separation of CEO and Chair, audit committees, equity-linked pay (stock, options), shareholder voting, the threat of takeover, and creditor covenants.

## Key Formulas

- Value per share: $P_0 = \dfrac{\text{Equity Value}}{\text{Shares Outstanding}}$
- Wealth effect of a project: $\Delta P = \dfrac{NPV}{\text{Shares}}$
- Agency cost: $AC = V_{aligned} - V_{actual}$

## Python Library Usage Examples

The standard library (`math`, `statistics`) and the scientific stack (`numpy`, `pandas`) appear throughout this course. Quick patterns for today's topic:

```python
import math, statistics
import numpy as np
import pandas as pd

scores = [62.5, 71.0, 80.5]
print(statistics.mean(scores), math.sqrt(statistics.variance(scores)))  # centre and spread
print(np.round(np.array(scores) / 100, 3))                              # rescale to 0-1
print(pd.Series(scores, name="governance").describe())                  # quick summary table
```

## Code Walkthrough (`corp_fin.py`)

The script is split into small, commented functions (one idea each) plus a demo block under `if __name__ == "__main__":`. Rates are decimals (0.08 = 8%).

```python
"""Day 01: Goals of Corporate Finance, Agency Problem & Corporate Governance."""
import statistics  # standard library: simple descriptive statistics


def value_per_share(equity_value, shares_outstanding):
    """Shareholder wealth is measured by the value of each share."""
    return equity_value / shares_outstanding


def wealth_effect(project_npv, shares_outstanding):
    """Change in value per share if a project with this NPV is accepted."""
    return project_npv / shares_outstanding


def agency_cost(value_if_aligned, value_actual):
    """Agency cost = value lost because managers deviate from owners' goals."""
    return value_if_aligned - value_actual


def executive_payoff(base_salary, bonus_pct, shares_owned, price_now, price_start):
    """Pay tied to the share price aligns managers with shareholders."""
    bonus = base_salary * bonus_pct if price_now > price_start else 0.0
    equity_gain = shares_owned * (price_now - price_start)
    return base_salary + bonus + equity_gain


def governance_score(independent_directors, board_size, ceo_is_chair,
                     audit_committee, insider_ownership_pct):
    """Return a 0-100 governance score built from four simple indicators."""
    independence = independent_directors / board_size    # share of outside directors
    chair_split = 0.0 if ceo_is_chair else 1.0            # CEO and Chair are different people
    audit = 1.0 if audit_committee else 0.0               # audit committee exists
    alignment = min(insider_ownership_pct / 10.0, 1.0)    # credit capped at 10% ownership
    weights = [0.35, 0.15, 0.20, 0.30]
    parts = [independence, chair_split, audit, alignment]
    return 100 * sum(w * p for w, p in zip(weights, parts))


if __name__ == "__main__":
    print("Value per share:", value_per_share(500_000_000, 25_000_000))
    print("Wealth effect of NPV 12m:", wealth_effect(12_000_000, 4_000_000))
    print("Agency cost:", agency_cost(520_000_000, 500_000_000))
    print("Executive payoff:", executive_payoff(300_000, 0.2, 10_000, 120.0, 100.0))
    firms = {
        "Firm A": governance_score(7, 10, False, True, 6.0),
        "Firm B": governance_score(3, 9, True, False, 1.0),
    }
    for name, score in firms.items():
        print(name, "governance score:", round(score, 1))
    print("Average score:", round(statistics.mean(firms.values()), 1))
```

## How to Use

```bash
cd Day-01
python corp_fin.py
```

Requires Python 3.9+ with `numpy` and `pandas` installed where imported (`pip install numpy pandas`).

## Practice Exercises

1. A project has NPV of 12 million and the firm has 4 million shares. How much does value per share change?
2. List three ways a board could make a CEO's pay more aligned with shareholders.

Try solving by hand first, then adapt the functions in `corp_fin.py` to check your answers.


> Revision note 1: Revised formula notation and clarified variable names.


> Revision note 2: Added a reminder to double-check units (percent vs decimal).


> Revision note 3: Expanded the practice-exercise hints for self-study.


> Revision note 4: Tidied wording in the theory section for readability.
