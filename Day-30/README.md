# Day 30 — Capstone — Company Financial Health Scorer, DCF & WACC Valuation Engine

**Date:** Tuesday, September 30, 2025  
**Level:** Junior / Undergraduate Corporate Finance

## Learning Objectives

- Score a company's financial health from key ratios and Altman Z.
- Build a multi-year DCF using FCFF and WACC.
- Bridge enterprise value to equity value per share.

## Theory

The capstone combines the month's tools:

1. **Health scorer:** liquidity, leverage, coverage, profitability and margin are scored, then cross-checked with the **Altman Z-score** (bankruptcy risk).
2. **WACC:** CAPM cost of equity plus after-tax cost of debt, weighted by market values.
3. **DCF:** project FCFF for an explicit period, add a Gordon-growth **terminal value**, discount at WACC to get enterprise value, subtract net debt for equity value, divide by shares.

Valuation is highly sensitive to WACC and terminal growth, so always show a sensitivity range.

## Key Formulas

- $Z = 1.2X_1 + 1.4X_2 + 3.3X_3 + 0.6X_4 + 1.0X_5$
- $k_e = R_f + \beta\,MRP$, $\quad WACC = w_e k_e + w_d k_d(1-t)$
- $EV = \sum_{t=1}^{N}\dfrac{FCFF_t}{(1+WACC)^t} + \dfrac{TV}{(1+WACC)^N}$, $\; TV = \dfrac{FCFF_N(1+g)}{WACC - g}$
- $Equity = EV - Net\ Debt$

## Python Library Usage Examples

The standard library (`math`, `statistics`) and the scientific stack (`numpy`, `pandas`) appear throughout this course. Quick patterns for today's topic:

```python
import math
import statistics
import numpy as np
import pandas as pd

waccs = np.array([0.09, 0.10, 0.11])
print(1 / (1 + waccs) ** 5)                            # discount factors for year 5
print(statistics.mean([85.0, 92.5, 78.4]))             # average of valuation scenarios
print(pd.Series(waccs, name="WACC").describe())
```

## Code Walkthrough (`corp_fin.py`)

The script is split into small, commented functions (one idea each) plus a demo block under `if __name__ == "__main__":`. Rates are decimals (0.08 = 8%).

```python
"""Day 30: Capstone - Company Financial Health Scorer, DCF & WACC Valuation Engine."""


def capm(risk_free, beta, market_risk_premium):
    """Cost of equity from CAPM."""
    return risk_free + beta * market_risk_premium


def wacc(equity_mv, debt_mv, cost_equity, cost_debt, tax_rate):
    """Weighted average cost of capital using market-value weights."""
    total = equity_mv + debt_mv
    return equity_mv / total * cost_equity + debt_mv / total * cost_debt * (1 - tax_rate)


def points(value, good, ok, higher_is_better=True, full=20):
    """Award full points at 'good', half at 'ok', otherwise zero."""
    if not higher_is_better:
        value, good, ok = -value, -good, -ok
    return full if value >= good else (full / 2 if value >= ok else 0)


def health_score(f):
    """Five ratio tests, 20 points each (0-100 overall)."""
    current = f["current_assets"] / f["current_liabilities"]
    debt_equity = f["total_debt"] / f["equity"]
    coverage = f["ebit"] / f["interest"]
    roe = f["net_income"] / f["equity"]
    margin = f["net_income"] / f["sales"]
    return (points(current, 1.5, 1.0) + points(debt_equity, 1.0, 2.0, False)
            + points(coverage, 5.0, 3.0) + points(roe, 0.15, 0.08) + points(margin, 0.10, 0.05))


def altman_z(f):
    """Altman Z-score for public manufacturers, with its risk zone."""
    ta = f["total_assets"]
    z = (1.2 * (f["current_assets"] - f["current_liabilities"]) / ta
         + 1.4 * f["retained_earnings"] / ta + 3.3 * f["ebit"] / ta
         + 0.6 * f["market_cap"] / f["total_liabilities"] + 1.0 * f["sales"] / ta)
    return z, ("safe" if z > 2.99 else "grey" if z > 1.81 else "distress")


def dcf_valuation(fcff0, growth_path, terminal_growth, wacc_rate, net_debt, shares):
    """Explicit-period FCFF plus Gordon terminal value, bridged to value per share."""
    flows, cf = [], fcff0
    for g in growth_path:
        cf *= 1 + g
        flows.append(cf)
    pv_flows = sum(c / (1 + wacc_rate) ** t for t, c in enumerate(flows, start=1))
    terminal = flows[-1] * (1 + terminal_growth) / (wacc_rate - terminal_growth)
    ev = pv_flows + terminal / (1 + wacc_rate) ** len(flows)
    return {"EV": ev, "Equity": ev - net_debt, "Per Share": (ev - net_debt) / shares}


if __name__ == "__main__":
    firm = dict(current_assets=500, current_liabilities=300, total_debt=400, equity=600,
                ebit=180, interest=30, net_income=110, sales=1200, total_assets=1300,
                total_liabilities=700, retained_earnings=350, market_cap=1500)
    print("Health score:", health_score(firm), "/ 100")
    print("Altman Z:", tuple(round(x, 2) if isinstance(x, float) else x for x in altman_z(firm)))
    ke = capm(0.045, 1.1, 0.06)
    w = wacc(1500, 400, ke, 0.07, 0.25)
    print("Cost of equity:", round(ke, 4), "| WACC:", round(w, 4))
    for wc in (w - 0.01, w, w + 0.01):
        v = dcf_valuation(100, [0.10, 0.09, 0.08, 0.06, 0.05], 0.03, wc, 250, 100)
        print(f"WACC {wc:.2%}: EV={v['EV']:.0f} Equity={v['Equity']:.0f} Per share={v['Per Share']:.2f}")
```

## How to Use

```bash
cd Day-30
python corp_fin.py
```

Requires Python 3.9+ with `numpy` and `pandas` installed where imported (`pip install numpy pandas`).

## Practice Exercises

1. Change terminal growth from 3% to 4% in the demo. How much does value per share change?
2. Add a second company dictionary and compare health scores and DCF values side by side.

Try solving by hand first, then adapt the functions in `corp_fin.py` to check your answers.


> Revision note 1: Revised formula notation and clarified variable names.


> Revision note 2: Added a reminder to double-check units (percent vs decimal).


> Revision note 3: Expanded the practice-exercise hints for self-study.


> Revision note 4: Tidied wording in the theory section for readability.


> Revision note 5: Cross-checked definitions against standard textbook notation.
