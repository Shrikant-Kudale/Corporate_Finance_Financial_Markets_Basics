# Day 14 — Risk-Adjusted Performance — Sharpe Ratio, Treynor Ratio & Jensen's Alpha

**Date:** Sunday, September 14, 2025  
**Level:** Junior / Undergraduate Corporate Finance

## Learning Objectives

- Compute Sharpe and Treynor ratios.
- Compute Jensen's alpha.
- Rank funds and understand when each measure is appropriate.

## Theory

Raw returns ignore risk. **Risk-adjusted** measures reward return per unit of risk:

- **Sharpe** uses total risk (standard deviation) - best for a whole portfolio.
- **Treynor** uses systematic risk (beta) - best for one component of a diversified portfolio.
- **Jensen's alpha** is the return above what CAPM predicts.

Rankings can differ between measures because they define risk differently.

## Key Formulas

- $Sharpe = \dfrac{R_p - R_f}{\sigma_p}$
- $Treynor = \dfrac{R_p - R_f}{\beta_p}$
- $\alpha_p = R_p - [R_f + \beta_p(R_m - R_f)]$

## Python Library Usage Examples

The standard library (`math`, `statistics`) and the scientific stack (`numpy`, `pandas`) appear throughout this course. Quick patterns for today's topic:

```python
import numpy as np
import pandas as pd
import statistics

excess = np.array([0.02, 0.01, -0.01, 0.03])
print(excess.mean() / statistics.stdev(excess))       # per-period Sharpe
df = pd.DataFrame({"fund": ["A", "B"], "sharpe": [0.8, 1.1]})
print(df.sort_values("sharpe", ascending=False))
```

## Code Walkthrough (`corp_fin.py`)

The script is split into small, commented functions (one idea each) plus a demo block under `if __name__ == "__main__":`. Rates are decimals (0.08 = 8%).

```python
"""Day 14: Risk-Adjusted Performance - Sharpe, Treynor & Jensen's Alpha."""
import pandas as pd


def sharpe_ratio(portfolio_return, risk_free, std_dev):
    """Excess return per unit of total risk."""
    return (portfolio_return - risk_free) / std_dev


def treynor_ratio(portfolio_return, risk_free, beta):
    """Excess return per unit of systematic risk."""
    return (portfolio_return - risk_free) / beta


def jensens_alpha(portfolio_return, risk_free, beta, market_return):
    """Return above the CAPM-required return."""
    required = risk_free + beta * (market_return - risk_free)
    return portfolio_return - required


def evaluate_funds(funds, risk_free, market_return):
    """Return a DataFrame with all three measures for each fund."""
    rows = []
    for name, f in funds.items():
        rows.append({
            "Fund": name,
            "Return": f["ret"],
            "Sharpe": sharpe_ratio(f["ret"], risk_free, f["sd"]),
            "Treynor": treynor_ratio(f["ret"], risk_free, f["beta"]),
            "Alpha": jensens_alpha(f["ret"], risk_free, f["beta"], market_return),
        })
    return pd.DataFrame(rows).set_index("Fund")


if __name__ == "__main__":
    rf, rm = 0.04, 0.09
    funds = {
        "Growth": {"ret": 0.12, "sd": 0.15, "beta": 1.20},
        "Balanced": {"ret": 0.08, "sd": 0.07, "beta": 0.60},
        "Index": {"ret": 0.09, "sd": 0.12, "beta": 1.00},
    }
    table = evaluate_funds(funds, rf, rm)
    print(table.round(4))
    for col in ("Sharpe", "Treynor", "Alpha"):
        print(f"Best by {col}:", table[col].idxmax())
```

## How to Use

```bash
cd Day-14
python corp_fin.py
```

Requires Python 3.9+ with `numpy` and `pandas` installed where imported (`pip install numpy pandas`).

## Practice Exercises

1. Fund: return 12%, sigma 15%, beta 1.2, Rf 4%, Rm 9%. Compute Sharpe, Treynor and alpha.
2. Why might a fund rank first on Treynor but last on Sharpe?

Try solving by hand first, then adapt the functions in `corp_fin.py` to check your answers.


> Revision note 1: Revised formula notation and clarified variable names.


> Revision note 2: Added a reminder to double-check units (percent vs decimal).


> Revision note 3: Expanded the practice-exercise hints for self-study.


> Revision note 4: Tidied wording in the theory section for readability.


> Revision note 5: Cross-checked definitions against standard textbook notation.


> Revision note 6: Added a short note on common student mistakes for this topic.
