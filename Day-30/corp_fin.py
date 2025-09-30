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
