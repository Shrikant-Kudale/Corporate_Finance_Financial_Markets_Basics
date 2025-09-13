# Day 13 — Systematic vs. Unsystematic Risk, Beta ($\beta$) & Security Market Line (CAPM)

**Date:** Saturday, September 13, 2025  
**Level:** Junior / Undergraduate Corporate Finance

## Learning Objectives

- Separate systematic from unsystematic risk.
- Estimate beta from return data.
- Use CAPM and the Security Market Line to find required return.

## Theory

**Unsystematic (specific) risk** can be diversified away; **systematic (market) risk** cannot. Because investors can diversify, the market only pays a premium for systematic risk, measured by **beta** - sensitivity to market returns.

The **CAPM** gives the required return. The **Security Market Line (SML)** plots required return against beta. A stock whose expected return lies above the SML has positive alpha (looks underpriced).

## Key Formulas

- $\beta_i = \dfrac{Cov(R_i, R_m)}{Var(R_m)}$
- $E(R_i) = R_f + \beta_i\,(E(R_m) - R_f)$
- $\sigma_i^2 = \beta_i^2\sigma_m^2 + \sigma_{\epsilon}^2$

## Python Library Usage Examples

The standard library (`math`, `statistics`) and the scientific stack (`numpy`, `pandas`) appear throughout this course. Quick patterns for today's topic:

```python
import math
import numpy as np
import pandas as pd

m = np.array([0.02, -0.01, 0.03, 0.01])
s = np.array([0.03, -0.02, 0.05, 0.01])
print(np.cov(s, m)[0, 1] / np.var(m, ddof=1))        # beta
print(np.polyfit(m, s, 1))                            # slope = beta, intercept = alpha
print(pd.Series(s).corr(pd.Series(m)) ** 2)           # R-squared
```

## Code Walkthrough (`corp_fin.py`)

The script is split into small, commented functions (one idea each) plus a demo block under `if __name__ == "__main__":`. Rates are decimals (0.08 = 8%).

```python
"""Day 13: Systematic vs. Unsystematic Risk, Beta & Security Market Line (CAPM)."""
import numpy as np


def beta(asset_returns, market_returns):
    """Beta = Cov(asset, market) / Var(market)."""
    cov = np.cov(asset_returns, market_returns, ddof=1)[0, 1]
    return float(cov / np.var(market_returns, ddof=1))


def capm_return(risk_free, beta_value, market_return):
    """Required return on the Security Market Line."""
    return risk_free + beta_value * (market_return - risk_free)


def risk_decomposition(asset_returns, market_returns):
    """Split total variance into systematic and unsystematic parts."""
    b = beta(asset_returns, market_returns)
    total = float(np.var(asset_returns, ddof=1))
    systematic = b ** 2 * float(np.var(market_returns, ddof=1))
    unsystematic = total - systematic
    return {"beta": b, "total": total, "systematic": systematic,
            "unsystematic": unsystematic, "r_squared": systematic / total}


def alpha(expected_return, risk_free, beta_value, market_return):
    """Excess of forecast return over the CAPM requirement."""
    return expected_return - capm_return(risk_free, beta_value, market_return)


def classify_beta(b):
    """Plain-language label for a beta value."""
    if b > 1.1:
        return "aggressive (amplifies market moves)"
    return "defensive (dampens market moves)" if b < 0.9 else "market-like"


if __name__ == "__main__":
    mkt = np.array([0.02, -0.01, 0.03, 0.01, -0.02, 0.04])
    stk = np.array([0.03, -0.02, 0.05, 0.01, -0.04, 0.06])
    parts = risk_decomposition(stk, mkt)
    for key, value in parts.items():
        print(f"{key:>13}: {value:.5f}")
    print("Beta type:", classify_beta(parts["beta"]))
    rf, rm = 0.04, 0.10
    for b in (0.5, 1.0, 1.3):
        print(f"Beta {b}: required return {capm_return(rf, b, rm):.4f}")
    print("Alpha for beta 0.8, forecast 9%:", round(alpha(0.09, rf, 0.8, rm), 4))
```

## How to Use

```bash
cd Day-13
python corp_fin.py
```

Requires Python 3.9+ with `numpy` and `pandas` installed where imported (`pip install numpy pandas`).

## Practice Exercises

1. Rf = 4%, market return = 10%, beta = 1.3. Find the required return.
2. A stock has beta 0.8 but you forecast 9% (Rf 4%, Rm 10%). Is alpha positive?

Try solving by hand first, then adapt the functions in `corp_fin.py` to check your answers.


> Revision note 1: Revised formula notation and clarified variable names.


> Revision note 2: Added a reminder to double-check units (percent vs decimal).


> Revision note 3: Expanded the practice-exercise hints for self-study.


> Revision note 4: Tidied wording in the theory section for readability.


> Revision note 5: Cross-checked definitions against standard textbook notation.


> Revision note 6: Added a short note on common student mistakes for this topic.
