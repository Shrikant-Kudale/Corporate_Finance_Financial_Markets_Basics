# Day 20 — Capital Structure Theory — Modigliani-Miller Propositions & Tax Shields

**Date:** Saturday, September 20, 2025  
**Level:** Junior / Undergraduate Corporate Finance

## Learning Objectives

- State Modigliani-Miller Propositions I and II with and without taxes.
- Value the interest tax shield.
- See how WACC changes as leverage rises.

## Theory

**MM without taxes:** capital structure is irrelevant to firm value (Proposition I); the cost of equity rises linearly with leverage to offset cheaper debt (Proposition II).

**MM with corporate taxes:** interest is deductible, so debt adds value equal to the **tax shield**; WACC falls as debt rises. In practice, **financial distress costs** and agency costs offset the shield, leading to a trade-off theory with an optimal debt level.

## Key Formulas

- No tax: $V_L = V_U$, $\quad k_e = k_0 + \dfrac{D}{E}(k_0 - k_d)$
- With tax: $V_L = V_U + tD$, $\quad k_e = k_0 + \dfrac{D}{E}(k_0 - k_d)(1-t)$
- Annual shield $= t \cdot k_d \cdot D$

## Python Library Usage Examples

The standard library (`math`, `statistics`) and the scientific stack (`numpy`, `pandas`) appear throughout this course. Quick patterns for today's topic:

```python
import numpy as np
import pandas as pd

de = np.array([0.0, 0.25, 0.5, 1.0])
ke = 0.10 + de * (0.10 - 0.05) * (1 - 0.25)           # MM II with tax
print(np.round(ke, 4))
print(pd.DataFrame({"D/E": de, "ke": ke}).set_index("D/E"))
```

## Code Walkthrough (`corp_fin.py`)

The script is split into small, commented functions (one idea each) plus a demo block under `if __name__ == "__main__":`. Rates are decimals (0.08 = 8%).

```python
"""Day 20: Capital Structure Theory - Modigliani-Miller Propositions & Tax Shields."""
import pandas as pd


def levered_value_no_tax(unlevered_value):
    """MM Proposition I (no taxes): leverage does not change firm value."""
    return unlevered_value


def levered_value_with_tax(unlevered_value, tax_rate, debt):
    """MM with taxes: add the PV of the interest tax shield (permanent debt)."""
    return unlevered_value + tax_rate * debt


def cost_of_equity(r_unlevered, cost_debt, debt_to_equity, tax_rate=0.0):
    """MM Proposition II; tax_rate=0 gives the no-tax version."""
    return r_unlevered + debt_to_equity * (r_unlevered - cost_debt) * (1 - tax_rate)


def wacc(ke, kd, debt_to_equity, tax_rate):
    """WACC expressed through D/E: weights are E/(D+E) and D/(D+E)."""
    we = 1 / (1 + debt_to_equity)
    return we * ke + (1 - we) * kd * (1 - tax_rate)


def annual_tax_shield(tax_rate, cost_debt, debt):
    """Tax saved each year because interest is deductible."""
    return tax_rate * cost_debt * debt


def leverage_table(r0, kd, tax_rate, ratios):
    """Show how ke and WACC move as D/E rises (with and without tax)."""
    rows = []
    for de in ratios:
        ke_no = cost_of_equity(r0, kd, de)
        ke_tax = cost_of_equity(r0, kd, de, tax_rate)
        rows.append({"D/E": de, "ke (no tax)": ke_no, "WACC (no tax)": wacc(ke_no, kd, de, 0.0),
                     "ke (tax)": ke_tax, "WACC (tax)": wacc(ke_tax, kd, de, tax_rate)})
    return pd.DataFrame(rows).set_index("D/E")


if __name__ == "__main__":
    vu, t, debt = 1_000.0, 0.25, 400.0
    print("VL (no tax):", levered_value_no_tax(vu))
    print("VL (with tax):", levered_value_with_tax(vu, t, debt))
    print("Annual tax shield at kd=5%:", annual_tax_shield(t, 0.05, debt))
    print(leverage_table(0.10, 0.05, t, [0.0, 0.25, 0.5, 1.0]).round(4))
```

## How to Use

```bash
cd Day-20
python corp_fin.py
```

Requires Python 3.9+ with `numpy` and `pandas` installed where imported (`pip install numpy pandas`).

## Practice Exercises

1. VU = 1,000, tax 25%, debt 400. Find VL with taxes and the PV of the tax shield.
2. k0 = 10%, kd = 5%, D/E = 0.5, no tax. Find ke.

Try solving by hand first, then adapt the functions in `corp_fin.py` to check your answers.


> Revision note 1: Revised formula notation and clarified variable names.


> Revision note 2: Added a reminder to double-check units (percent vs decimal).


> Revision note 3: Expanded the practice-exercise hints for self-study.


> Revision note 4: Tidied wording in the theory section for readability.


> Revision note 5: Cross-checked definitions against standard textbook notation.
