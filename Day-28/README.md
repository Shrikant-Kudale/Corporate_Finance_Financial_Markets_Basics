# Day 28 — Mergers & Acquisitions (M&A) — Synergy Valuation & Accretion/Dilution Basics

**Date:** Sunday, September 28, 2025  
**Level:** Junior / Undergraduate Corporate Finance

## Learning Objectives

- Value merger synergies.
- Decide whether an acquisition creates value for the acquirer.
- Test accretion or dilution of EPS in a stock deal.

## Theory

Acquisitions create value only if the **synergies** (cost savings, revenue gains) exceed the **premium** paid over the target's standalone market value. The acquirer's NPV is synergy value minus premium; the target's shareholders capture the premium.

In a stock deal, new shares are issued at an **exchange ratio**. The deal is **accretive** if pro-forma EPS exceeds the acquirer's standalone EPS and **dilutive** otherwise. EPS accretion alone does not prove value creation.

## Key Formulas

- Synergy value (growing perpetuity): $V_{syn} = \dfrac{S_1}{r - g}$
- Premium $= (Offer - Market\ Price) \times Target\ Shares$
- $NPV_{acquirer} = V_{syn} - Premium$
- Pro-forma EPS $= \dfrac{NI_A + NI_T + S(1-t)}{Shares_A + New\ Shares}$

## Python Library Usage Examples

The standard library (`math`, `statistics`) and the scientific stack (`numpy`, `pandas`) appear throughout this course. Quick patterns for today's topic:

```python
import math
import numpy as np
import pandas as pd

syn = 20 * (1.02 ** np.arange(0, 5))
pv = syn / 1.10 ** np.arange(1, 6)
print(pv.round(2), math.fsum(pv))
print(pd.Series(pv, index=range(1, 6), name="PV of synergy"))
```

## Code Walkthrough (`corp_fin.py`)

The script is split into small, commented functions (one idea each) plus a demo block under `if __name__ == "__main__":`. Rates are decimals (0.08 = 8%).

```python
"""Day 28: Mergers & Acquisitions - Synergy Valuation & Accretion/Dilution Basics."""


def synergy_value(first_year_synergy, growth, discount_rate):
    """Growing-perpetuity value of after-tax synergies."""
    return first_year_synergy / (discount_rate - growth)


def acquisition_premium(offer_price, market_price, target_shares):
    """Total premium paid over the target's market value."""
    return (offer_price - market_price) * target_shares


def acquirer_npv(synergies_value, premium):
    """Value created (destroyed) for the acquiring shareholders."""
    return synergies_value - premium


def exchange_ratio(offer_price, acquirer_price):
    """Acquirer shares issued per target share."""
    return offer_price / acquirer_price


def pro_forma_eps(ni_acquirer, ni_target, pretax_synergies, tax_rate,
                  acquirer_shares, new_shares):
    """EPS of the combined company in an all-stock deal."""
    combined = ni_acquirer + ni_target + pretax_synergies * (1 - tax_rate)
    return combined / (acquirer_shares + new_shares)


def accretion_dilution(eps_standalone, eps_pro_forma):
    """Return the label and percentage change in EPS."""
    change = eps_pro_forma / eps_standalone - 1
    return ("accretive" if change > 0 else "dilutive"), change * 100


def breakeven_pretax_synergies(ni_acquirer, ni_target, tax_rate, acquirer_shares,
                               new_shares, eps_standalone):
    """Pre-tax synergies needed so that pro-forma EPS equals standalone EPS."""
    needed_income = eps_standalone * (acquirer_shares + new_shares)
    return (needed_income - ni_acquirer - ni_target) / (1 - tax_rate)


if __name__ == "__main__":
    market, offer, t_shares = 50.0, 58.0, 10.0          # money in millions
    v_syn = synergy_value(20.0, 0.02, 0.10)
    prem = acquisition_premium(offer, market, t_shares)
    print("Synergy value:", round(v_syn, 1), "| Premium:", prem, "| Acquirer NPV:", round(acquirer_npv(v_syn, prem), 1))
    a_ni, a_sh, a_px, t_ni = 300.0, 100.0, 40.0, 40.0
    new_sh = exchange_ratio(offer, a_px) * t_shares
    eps0 = a_ni / a_sh
    eps1 = pro_forma_eps(a_ni, t_ni, 25.0, 0.25, a_sh, new_sh)
    print("Exchange ratio:", exchange_ratio(offer, a_px), "| New shares:", new_sh)
    print("Standalone EPS:", round(eps0, 3), "| Pro forma:", round(eps1, 3), accretion_dilution(eps0, eps1))
    print("Break-even pre-tax synergies:", round(breakeven_pretax_synergies(a_ni, t_ni, 0.25, a_sh, new_sh, eps0), 2))
```

## How to Use

```bash
cd Day-28
python corp_fin.py
```

Requires Python 3.9+ with `numpy` and `pandas` installed where imported (`pip install numpy pandas`).

## Practice Exercises

1. After-tax synergies of 20 grow 2% forever; r = 10%. Value the synergies.
2. Target market cap 500, offer 580. What premium is paid and is NPV positive for the acquirer?

Try solving by hand first, then adapt the functions in `corp_fin.py` to check your answers.


> Revision note 1: Revised formula notation and clarified variable names.


> Revision note 2: Added a reminder to double-check units (percent vs decimal).


> Revision note 3: Expanded the practice-exercise hints for self-study.


> Revision note 4: Tidied wording in the theory section for readability.


> Revision note 5: Cross-checked definitions against standard textbook notation.
