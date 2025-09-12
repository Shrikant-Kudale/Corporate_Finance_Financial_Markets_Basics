# Day 12 — Portfolio Diversification, Covariance & Two-Asset Portfolio Variance

**Date:** Friday, September 12, 2025  
**Level:** Junior / Undergraduate Corporate Finance

## Learning Objectives

- Compute covariance and correlation of two assets.
- Calculate two-asset portfolio return and variance.
- See how correlation drives diversification benefits.

## Theory

Portfolio return is the weighted average of asset returns, but portfolio **risk is not**. Variance also depends on the **covariance** between assets. When correlation is below +1, combining assets reduces risk below the weighted average of their individual risks. At $\rho = -1$ risk can be eliminated entirely.

The **minimum-variance portfolio** gives the weights with the lowest possible risk for two assets.

## Key Formulas

- $Cov(A,B) = \rho_{AB}\sigma_A\sigma_B$
- $R_p = w_A R_A + w_B R_B$
- $\sigma_p^2 = w_A^2\sigma_A^2 + w_B^2\sigma_B^2 + 2w_Aw_B\rho_{AB}\sigma_A\sigma_B$
- $w_A^{min} = \dfrac{\sigma_B^2 - \rho\sigma_A\sigma_B}{\sigma_A^2 + \sigma_B^2 - 2\rho\sigma_A\sigma_B}$

## Python Library Usage Examples

The standard library (`math`, `statistics`) and the scientific stack (`numpy`, `pandas`) appear throughout this course. Quick patterns for today's topic:

```python
import math
import numpy as np
import pandas as pd

a = [0.02, 0.05, -0.01, 0.04]
b = [0.01, 0.03, 0.00, 0.02]
print(np.cov(a, b, ddof=1))                  # 2x2 covariance matrix
print(np.corrcoef(a, b)[0, 1])
print(pd.DataFrame({"A": a, "B": b}).corr())
```

## Code Walkthrough (`corp_fin.py`)

The script is split into small, commented functions (one idea each) plus a demo block under `if __name__ == "__main__":`. Rates are decimals (0.08 = 8%).

```python
"""Day 12: Portfolio Diversification, Covariance & Two-Asset Portfolio Variance."""
import math
import numpy as np


def covariance(a, b):
    """Sample covariance of two return series."""
    return float(np.cov(a, b, ddof=1)[0, 1])


def correlation(a, b):
    """Pearson correlation between two return series."""
    return float(np.corrcoef(a, b)[0, 1])


def portfolio_return(w_a, r_a, r_b):
    """Weighted average return of a two-asset portfolio."""
    return w_a * r_a + (1 - w_a) * r_b


def portfolio_variance(w_a, sigma_a, sigma_b, rho):
    """Two-asset portfolio variance (weights sum to 1)."""
    w_b = 1 - w_a
    return ((w_a * sigma_a) ** 2 + (w_b * sigma_b) ** 2
            + 2 * w_a * w_b * rho * sigma_a * sigma_b)


def min_variance_weight(sigma_a, sigma_b, rho):
    """Weight in asset A that minimises portfolio variance."""
    cov = rho * sigma_a * sigma_b
    return (sigma_b ** 2 - cov) / (sigma_a ** 2 + sigma_b ** 2 - 2 * cov)


def diversification_table(w_a, sigma_a, sigma_b, rhos):
    """Portfolio volatility for several correlations."""
    return {rho: math.sqrt(portfolio_variance(w_a, sigma_a, sigma_b, rho)) for rho in rhos}


if __name__ == "__main__":
    a = [0.02, 0.05, -0.01, 0.04, 0.03]
    b = [0.01, 0.03, 0.00, 0.02, 0.02]
    print("Cov:", round(covariance(a, b), 6), "Corr:", round(correlation(a, b), 3))
    s_a, s_b, rho = 0.20, 0.10, 0.30
    var = portfolio_variance(0.5, s_a, s_b, rho)
    print("Portfolio return:", portfolio_return(0.5, 0.12, 0.07))
    print("Portfolio volatility:", round(math.sqrt(var), 4))
    w = min_variance_weight(s_a, s_b, rho)
    print("Min-variance weight in A:", round(w, 4),
          "-> vol", round(math.sqrt(portfolio_variance(w, s_a, s_b, rho)), 4))
    for r, v in diversification_table(0.5, s_a, s_b, [1, 0.5, 0, -0.5, -1]).items():
        print(f"rho={r:>4}: vol={v:.4f}")
```

## How to Use

```bash
cd Day-12
python corp_fin.py
```

Requires Python 3.9+ with `numpy` and `pandas` installed where imported (`pip install numpy pandas`).

## Practice Exercises

1. sigma_A = 20%, sigma_B = 10%, rho = 0.3, weights 50/50. Compute portfolio volatility.
2. Find the minimum-variance weight in asset A for the same inputs.

Try solving by hand first, then adapt the functions in `corp_fin.py` to check your answers.


> Revision note 1: Revised formula notation and clarified variable names.


> Revision note 2: Added a reminder to double-check units (percent vs decimal).


> Revision note 3: Expanded the practice-exercise hints for self-study.


> Revision note 4: Tidied wording in the theory section for readability.


> Revision note 5: Cross-checked definitions against standard textbook notation.


> Revision note 6: Added a short note on common student mistakes for this topic.


> Revision note 7: Revised formula notation and clarified variable names.
