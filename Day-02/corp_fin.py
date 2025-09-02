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
