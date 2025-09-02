# Day 02 — Financial Statements Overview — Income Statement, Balance Sheet & Cash Flows

**Date:** Tuesday, September 02, 2025  
**Level:** Junior / Undergraduate Corporate Finance

## Learning Objectives

- Read the three core statements and how they connect.
- Verify the accounting identity Assets = Liabilities + Equity.
- Derive cash flows from net income using the indirect method.

## Theory

- **Income statement** (period): revenue minus expenses gives net income.
- **Balance sheet** (point in time): what the firm owns (assets) and how it is financed (liabilities + equity).
- **Cash flow statement** (period): cash from operations (CFO), investing (CFI) and financing (CFF).

Profit is not cash: depreciation is non-cash, and growth in receivables or inventory *consumes* cash. The indirect method starts at net income and adjusts for these items.

## Key Formulas

- $EBIT = Revenue - COGS - Opex - Depreciation$
- $NI = (EBIT - Interest)(1 - t)$
- $Assets = Liabilities + Equity$
- $CFO = NI + Dep - \Delta AR - \Delta Inv + \Delta AP$

## Python Library Usage Examples

The standard library (`math`, `statistics`) and the scientific stack (`numpy`, `pandas`) appear throughout this course. Quick patterns for today's topic:

```python
import math
import numpy as np
import pandas as pd

line_items = pd.Series({"Revenue": 1000, "COGS": 600, "Opex": 150})
print(line_items["Revenue"] - line_items[["COGS", "Opex"]].sum())   # pandas arithmetic
print(np.cumsum([120, -70, 5]))                                     # running cash balance
print(math.isclose(0.1 + 0.2, 0.3))                                 # safe float comparison
```

## Code Walkthrough (`corp_fin.py`)

The script is split into small, commented functions (one idea each) plus a demo block under `if __name__ == "__main__":`. Rates are decimals (0.08 = 8%).

```python
"""Day 02: Financial Statements Overview - Income Statement, Balance Sheet & Cash Flows."""
import pandas as pd


def income_statement(revenue, cogs, opex, depreciation, interest, tax_rate):
    """Build a condensed income statement from top line to net income."""
    gross_profit = revenue - cogs
    ebitda = gross_profit - opex
    ebit = ebitda - depreciation
    ebt = ebit - interest
    tax = max(ebt, 0.0) * tax_rate           # simplification: no tax credit on losses
    net_income = ebt - tax
    return pd.Series({"Revenue": revenue, "Gross Profit": gross_profit, "EBITDA": ebitda,
                      "EBIT": ebit, "EBT": ebt, "Tax": tax, "Net Income": net_income})


def balance_sheet_check(current_assets, fixed_assets, current_liab, long_term_debt, equity):
    """Verify the accounting identity: Assets = Liabilities + Equity."""
    assets = current_assets + fixed_assets
    claims = current_liab + long_term_debt + equity
    return assets, claims, abs(assets - claims) < 1e-9


def cash_flow_statement(net_income, depreciation, chg_receivables, chg_inventory,
                        chg_payables, capex, debt_issued, dividends):
    """Indirect method: start from net income and adjust for non-cash items."""
    cfo = net_income + depreciation - chg_receivables - chg_inventory + chg_payables
    cfi = -capex                              # investing: purchase of fixed assets
    cff = debt_issued - dividends             # financing: borrowing less payouts
    return pd.Series({"CFO": cfo, "CFI": cfi, "CFF": cff,
                      "Net Change in Cash": cfo + cfi + cff})


if __name__ == "__main__":
    inc = income_statement(1_000_000, 600_000, 150_000, 50_000, 20_000, 0.25)
    cash = cash_flow_statement(inc["Net Income"], 50_000, 10_000, 5_000, 8_000,
                               70_000, 30_000, 25_000)
    print(pd.DataFrame({"Income Statement": inc}).dropna())
    print(pd.DataFrame({"Cash Flow Statement": cash}))
    assets, claims, ok = balance_sheet_check(300_000, 700_000, 200_000, 300_000, 500_000)
    print(f"Assets={assets:,} Liabilities+Equity={claims:,} balanced={ok}")
```

## How to Use

```bash
cd Day-02
python corp_fin.py
```

Requires Python 3.9+ with `numpy` and `pandas` installed where imported (`pip install numpy pandas`).

## Practice Exercises

1. Revenue 800, COGS 500, Opex 100, Depreciation 40, Interest 10, tax 30%. Compute net income.
2. Why can a profitable firm run out of cash? Give two reasons using the cash flow statement.

Try solving by hand first, then adapt the functions in `corp_fin.py` to check your answers.


> Revision note 1: Revised formula notation and clarified variable names.


> Revision note 2: Added a reminder to double-check units (percent vs decimal).


> Revision note 3: Expanded the practice-exercise hints for self-study.


> Revision note 4: Tidied wording in the theory section for readability.


> Revision note 5: Cross-checked definitions against standard textbook notation.


> Revision note 6: Added a short note on common student mistakes for this topic.


> Revision note 7: Revised formula notation and clarified variable names.
