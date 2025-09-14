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
