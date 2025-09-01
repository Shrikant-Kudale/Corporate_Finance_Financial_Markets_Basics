# Corporate-Finance-Financial-Markets-Basics

A 30-day, junior/undergraduate-level course in **corporate finance and financial markets**, September 1-30, 2025. Each day pairs a clear theory guide with a short, heavily commented Python script.

**Topics:** financial statement and ratio analysis, DuPont, free cash flow, loans and bonds, stock valuation, portfolio risk and return, CAPM, WACC, capital budgeting, leverage, capital structure, dividend policy, working capital, inventory, markets, EMH, derivatives, M&A, risk management and a capstone valuation engine.

## Repository Layout

```
Corporate-Finance-Financial-Markets-Basics/
├── README.md
├── repo_metadata.json
├── backdate_commit_pipeline.py
├── Day-01/ ... Day-30/
│   ├── README.md        # theory, formulas, library examples, code walkthrough
│   ├── corp_fin.py      # 35-80 line calculator / analyzer
│   └── metadata.json    # day, date, topic, commit messages
```

## 30-Day Curriculum

| Day | Date | Topic |
|-----|------|-------|
| [Day-01](Day-01/) | 2025-09-01 | Goals of Corporate Finance, Agency Problem & Corporate Governance |
| [Day-02](Day-02/) | 2025-09-02 | Financial Statements Overview — Income Statement, Balance Sheet & Cash Flows |
| [Day-03](Day-03/) | 2025-09-03 | Liquidity & Solvency Ratios — Current, Quick, Debt-to-Equity & Interest Coverage |
| [Day-04](Day-04/) | 2025-09-04 | Profitability & Efficiency Ratios — ROE, ROA, Asset Turnover & DuPont Decomposition |
| [Day-05](Day-05/) | 2025-09-05 | Free Cash Flow to Firm (FCFF) & Free Cash Flow to Equity (FCFE) |
| [Day-06](Day-06/) | 2025-09-06 | Loan Amortization Schedules & Equal Monthly Installment (EMI) Math |
| [Day-07](Day-07/) | 2025-09-07 | Bond Fundamentals — Coupon Rate, Par Value, Discount/Premium Pricing |
| [Day-08](Day-08/) | 2025-09-08 | Yield to Maturity (YTM), Current Yield & Interest Rate Risk (Duration Basics) |
| [Day-09](Day-09/) | 2025-09-09 | Equity Valuation — Dividend Discount Model (DDM) & Gordon Growth Model |
| [Day-10](Day-10/) | 2025-09-10 | Relative Valuation Multiples — P/E, EV/EBITDA, P/B & PEG Ratios |
| [Day-11](Day-11/) | 2025-09-11 | Historical Return, Arithmetic vs. Geometric Mean (CAGR) & Volatility |
| [Day-12](Day-12/) | 2025-09-12 | Portfolio Diversification, Covariance & Two-Asset Portfolio Variance |
| [Day-13](Day-13/) | 2025-09-13 | Systematic vs. Unsystematic Risk, Beta ($\beta$) & Security Market Line (CAPM) |
| [Day-14](Day-14/) | 2025-09-14 | Risk-Adjusted Performance — Sharpe Ratio, Treynor Ratio & Jensen's Alpha |
| [Day-15](Day-15/) | 2025-09-15 | Cost of Debt, Cost of Preferred Stock & Cost of Equity Estimation |
| [Day-16](Day-16/) | 2025-09-16 | Weighted Average Cost of Capital (WACC) & Hurdle Rate Computation |
| [Day-17](Day-17/) | 2025-09-17 | Capital Budgeting — Estimating Incremental Operating Cash Flows |
| [Day-18](Day-18/) | 2025-09-18 | Capital Rationing, Mutually Exclusive Projects & Equivalent Annual Annuity (EAA) |
| [Day-19](Day-19/) | 2025-09-19 | Operating Leverage (DOL), Financial Leverage (DFL) & Combined Leverage (DCL) |
| [Day-20](Day-20/) | 2025-09-20 | Capital Structure Theory — Modigliani-Miller Propositions & Tax Shields |
| [Day-21](Day-21/) | 2025-09-21 | Dividend Policy — Payout Ratios, Stock Splits, Buybacks & Clientele Effect |
| [Day-22](Day-22/) | 2025-09-22 | Working Capital Management & Cash Conversion Cycle ($CCC = DIO + DSO - DPO$) |
| [Day-23](Day-23/) | 2025-09-23 | Inventory Management — Economic Order Quantity (EOQ) & Reorder Point |
| [Day-24](Day-24/) | 2025-09-24 | Accounts Receivable Credit Policy & Cash Budgeting Basics |
| [Day-25](Day-25/) | 2025-09-25 | Money Markets vs. Capital Markets, Primary IPOs & Secondary Exchanges |
| [Day-26](Day-26/) | 2025-09-26 | Efficient Market Hypothesis (Weak, Semi-Strong & Strong Forms) |
| [Day-27](Day-27/) | 2025-09-27 | Basics of Derivatives — Forwards, Futures & Option Payoff Diagrams |
| [Day-28](Day-28/) | 2025-09-28 | Mergers & Acquisitions (M&A) — Synergy Valuation & Accretion/Dilution Basics |
| [Day-29](Day-29/) | 2025-09-29 | Corporate Risk Management — Foreign Exchange & Interest Rate Hedging |
| [Day-30](Day-30/) | 2025-09-30 | Capstone — Company Financial Health Scorer, DCF & WACC Valuation Engine |

## Requirements

- Python 3.9+
- `numpy`, `pandas` (`pip install numpy pandas`); `math` and `statistics` are in the standard library

## Running a Day

```bash
cd Day-01
python corp_fin.py
```

## Backdated Commit Pipeline

`backdate_commit_pipeline.py` builds a Git history for Sept 1-30, 2025 (daytime timestamps, +05:30).

1. Create an **empty** repository on GitHub and copy its URL.
2. From the repository root run `python backdate_commit_pipeline.py`.
3. Enter the URL, then the minimum (default 2) and maximum (default 5) commits per day.
4. Review the summary table and answer `y` at the prompt to run `git push -u origin main`.

The script removes a stale `.git/index.lock`, initialises Git on `main` if needed, checks `user.name`/`user.email`, stages files gradually across each day's commits, and appends small revision notes to that day's `README.md` when it needs extra commits. Every git command has a 15-second timeout (the final push allows longer).

## Disclaimer

Educational material only, not investment advice. Numbers in the demos are illustrative.
