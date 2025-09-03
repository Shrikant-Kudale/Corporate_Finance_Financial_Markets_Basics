"""Day 03: Liquidity & Solvency Ratios - Current, Quick, Debt-to-Equity & Interest Coverage."""
import pandas as pd


def liquidity_ratios(cash, receivables, inventory, current_liabilities):
    """Short-term ability to pay bills."""
    current_assets = cash + receivables + inventory
    return {"Current": current_assets / current_liabilities,
            "Quick": (cash + receivables) / current_liabilities,   # excludes inventory
            "Cash": cash / current_liabilities}


def solvency_ratios(total_debt, total_equity, total_assets, ebit, interest):
    """Long-term leverage and ability to service debt."""
    return {"Debt/Equity": total_debt / total_equity,
            "Debt Ratio": total_debt / total_assets,
            "Equity Multiplier": total_assets / total_equity,
            "Interest Coverage": ebit / interest}


def interpret(ratios):
    """Return plain-English flags using common rules of thumb."""
    notes = []
    if ratios["Current"] < 1.0:
        notes.append("Current ratio below 1: possible liquidity strain")
    if ratios["Quick"] < 1.0:
        notes.append("Quick ratio below 1: relies on inventory to pay bills")
    if ratios["Interest Coverage"] < 3.0:
        notes.append("Interest coverage below 3: thin safety margin")
    if ratios["Debt/Equity"] > 2.0:
        notes.append("High leverage: debt is more than twice equity")
    return notes or ["No red flags under these simple rules"]


def analyze(name, firm):
    """Combine both ratio groups for one firm into a Series."""
    out = liquidity_ratios(firm["cash"], firm["ar"], firm["inv"], firm["cl"])
    out.update(solvency_ratios(firm["debt"], firm["equity"], firm["assets"],
                               firm["ebit"], firm["interest"]))
    return pd.Series(out, name=name)


if __name__ == "__main__":
    firms = {
        "SteadyCo": dict(cash=80, ar=120, inv=100, cl=150, debt=300, equity=400,
                         assets=700, ebit=120, interest=25),
        "StretchCo": dict(cash=20, ar=60, inv=140, cl=220, debt=700, equity=250,
                          assets=950, ebit=70, interest=45),
    }
    table = pd.DataFrame([analyze(n, f) for n, f in firms.items()])
    print(table.round(2).T)
    for name in table.index:
        print(name, "->", "; ".join(interpret(table.loc[name])))
