# Day 06 — Loan Amortization Schedules & Equal Monthly Installment (EMI) Math

**Date:** Saturday, September 06, 2025  
**Level:** Junior / Undergraduate Corporate Finance

## Learning Objectives

- Derive the equal monthly installment (EMI) of an amortising loan.
- Split each payment into interest and principal.
- Quantify the benefit of prepaying a loan.

## Theory

An **amortising loan** is repaid in equal installments. Early payments are mostly interest; later payments are mostly principal because interest is charged on the outstanding balance. The EMI is the level payment whose present value equals the loan amount: it is an ordinary annuity.

Prepayment reduces the balance sooner, so total interest falls substantially even for modest extra payments.

## Key Formulas

- $EMI = P \cdot \dfrac{r(1+r)^n}{(1+r)^n - 1}$, with $r = \dfrac{annual\ rate}{12}$
- $Interest_t = r \times Balance_{t-1}$
- $Principal_t = EMI - Interest_t$

## Python Library Usage Examples

The standard library (`math`, `statistics`) and the scientific stack (`numpy`, `pandas`) appear throughout this course. Quick patterns for today's topic:

```python
import math
import numpy as np
import pandas as pd

r, n = 0.09 / 12, 24
print(math.pow(1 + r, n))                          # compounding factor
print(np.round(np.array([r, n]), 5))                # monthly rate and number of periods
print(pd.DataFrame({"month": range(1, 4)}).assign(balance=[100, 66, 33]))
```

## Code Walkthrough (`corp_fin.py`)

The script is split into small, commented functions (one idea each) plus a demo block under `if __name__ == "__main__":`. Rates are decimals (0.08 = 8%).

```python
"""Day 06: Loan Amortization Schedules & Equal Monthly Installment (EMI) Math."""
import pandas as pd


def emi(principal, annual_rate, months):
    """Level monthly payment for an amortising loan (annual_rate as decimal)."""
    r = annual_rate / 12
    if r == 0:
        return principal / months
    factor = (1 + r) ** months
    return principal * r * factor / (factor - 1)


def amortization_schedule(principal, annual_rate, months):
    """Month-by-month split into interest and principal."""
    payment = emi(principal, annual_rate, months)
    balance = principal
    rows = []
    for m in range(1, months + 1):
        interest = balance * annual_rate / 12
        principal_paid = payment - interest
        balance = max(balance - principal_paid, 0.0)
        rows.append({"Month": m, "Payment": payment, "Interest": interest,
                     "Principal": principal_paid, "Balance": balance})
    return pd.DataFrame(rows).set_index("Month")


def months_with_prepayment(principal, annual_rate, base_months, extra):
    """Months needed if an extra amount is paid every month."""
    payment = emi(principal, annual_rate, base_months) + extra
    balance, months = principal, 0
    while balance > 0.005 and months < 1000:
        balance = balance * (1 + annual_rate / 12) - payment
        months += 1
    return months


if __name__ == "__main__":
    loan, rate, n = 500_000, 0.09, 60
    schedule = amortization_schedule(loan, rate, n)
    print("EMI:", round(emi(loan, rate, n), 2))
    print("Total interest:", round(schedule["Interest"].sum(), 2))
    print(schedule.head(3).round(2))
    print(schedule.tail(1).round(2))
    fast = months_with_prepayment(loan, rate, n, 2_000)
    print("Months with 2,000 extra per month:", fast, "(saved", n - fast, ")")
```

## How to Use

```bash
cd Day-06
python corp_fin.py
```

Requires Python 3.9+ with `numpy` and `pandas` installed where imported (`pip install numpy pandas`).

## Practice Exercises

1. Loan 500,000 at 9% for 5 years. Compute the EMI and total interest.
2. Add an extra 2,000 per month. How many months are saved?

Try solving by hand first, then adapt the functions in `corp_fin.py` to check your answers.


> Revision note 1: Revised formula notation and clarified variable names.


> Revision note 2: Added a reminder to double-check units (percent vs decimal).


> Revision note 3: Expanded the practice-exercise hints for self-study.


> Revision note 4: Tidied wording in the theory section for readability.


> Revision note 5: Cross-checked definitions against standard textbook notation.
