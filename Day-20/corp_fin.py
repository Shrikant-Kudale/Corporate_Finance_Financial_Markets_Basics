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
