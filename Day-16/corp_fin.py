"""Day 16: Weighted Average Cost of Capital (WACC) & Hurdle Rate Computation."""
import pandas as pd


def capital_weights(equity_mv, debt_mv, preferred_mv=0.0):
    """Market-value weights of each capital source."""
    total = equity_mv + debt_mv + preferred_mv
    return equity_mv / total, debt_mv / total, preferred_mv / total


def wacc(equity_mv, debt_mv, cost_equity, cost_debt, tax_rate,
         preferred_mv=0.0, cost_preferred=0.0):
    """Weighted average of after-tax component costs."""
    we, wd, wp = capital_weights(equity_mv, debt_mv, preferred_mv)
    return we * cost_equity + wd * cost_debt * (1 - tax_rate) + wp * cost_preferred


def hurdle_rate(wacc_value, risk_adjustment=0.0):
    """Project-specific required return."""
    return wacc_value + risk_adjustment


def accept_project(irr, hurdle):
    """Accept when IRR beats the hurdle rate."""
    return irr > hurdle


def wacc_breakdown(equity_mv, debt_mv, ke, kd, tax_rate):
    """Table showing each source's contribution to WACC."""
    we, wd, _ = capital_weights(equity_mv, debt_mv)
    rows = [
        {"Source": "Equity", "Weight": we, "Cost": ke, "Contribution": we * ke},
        {"Source": "Debt (after-tax)", "Weight": wd, "Cost": kd * (1 - tax_rate),
         "Contribution": wd * kd * (1 - tax_rate)},
    ]
    return pd.DataFrame(rows).set_index("Source")


if __name__ == "__main__":
    e, d, ke, kd, t = 600.0, 400.0, 0.12, 0.08, 0.25
    print(wacc_breakdown(e, d, ke, kd, t).round(4))
    w = wacc(e, d, ke, kd, t)
    print("WACC:", round(w, 4))
    h = hurdle_rate(w, 0.02)
    print("Hurdle for a riskier project:", round(h, 4))
    print("Accept IRR 11%?", accept_project(0.11, h))
    print("With preferred:", round(wacc(500, 300, ke, kd, t, 200, 0.09), 4))
