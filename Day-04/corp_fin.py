"""Day 04: Profitability & Efficiency Ratios - ROE, ROA, Asset Turnover & DuPont."""
import pandas as pd


def basic_ratios(net_income, sales, assets, equity):
    """Core profitability and efficiency measures."""
    return {"Net Margin": net_income / sales,
            "ROA": net_income / assets,
            "ROE": net_income / equity,
            "Asset Turnover": sales / assets}


def dupont_3(net_income, sales, assets, equity):
    """ROE = margin x turnover x equity multiplier."""
    margin = net_income / sales
    turnover = sales / assets
    multiplier = assets / equity
    return {"Net Margin": margin, "Asset Turnover": turnover,
            "Equity Multiplier": multiplier, "ROE": margin * turnover * multiplier}


def dupont_5(net_income, ebt, ebit, sales, assets, equity):
    """Extended DuPont separating tax and interest burdens."""
    tax_burden = net_income / ebt            # share of pre-tax profit kept after tax
    interest_burden = ebt / ebit             # share of EBIT left after interest
    ebit_margin = ebit / sales
    turnover = sales / assets
    multiplier = assets / equity
    roe = tax_burden * interest_burden * ebit_margin * turnover * multiplier
    return {"Tax Burden": tax_burden, "Interest Burden": interest_burden,
            "EBIT Margin": ebit_margin, "Asset Turnover": turnover,
            "Equity Multiplier": multiplier, "ROE": roe}


def main_driver(d):
    """Name the DuPont factor that looks strongest relative to simple benchmarks."""
    if d["Equity Multiplier"] > 2.5:
        return "leverage-driven"
    return "margin-driven" if d["Net Margin"] > 0.10 else "efficiency-driven"


if __name__ == "__main__":
    print(pd.Series(basic_ratios(60, 750, 500, 250)).round(4))
    d3 = dupont_3(60, 750, 500, 250)
    print(pd.Series(d3).round(4))
    print("Driver:", main_driver(d3))
    d5 = dupont_5(60, 80, 100, 750, 500, 250)
    print(pd.Series(d5).round(4))
