"""Day 19: Operating Leverage (DOL), Financial Leverage (DFL) & Combined Leverage (DCL)."""
import pandas as pd


def contribution(price, variable_cost, quantity):
    """Sales less variable costs."""
    return quantity * (price - variable_cost)


def ebit(price, variable_cost, quantity, fixed_costs):
    """Operating profit."""
    return contribution(price, variable_cost, quantity) - fixed_costs


def breakeven_quantity(price, variable_cost, fixed_costs):
    """Units needed for EBIT = 0."""
    return fixed_costs / (price - variable_cost)


def dol(price, variable_cost, quantity, fixed_costs):
    """Degree of operating leverage = contribution / EBIT."""
    return contribution(price, variable_cost, quantity) / ebit(price, variable_cost, quantity, fixed_costs)


def dfl(ebit_value, interest):
    """Degree of financial leverage = EBIT / (EBIT - interest)."""
    return ebit_value / (ebit_value - interest)


def sensitivity(dcl_value, sales_changes):
    """Estimated % change in EPS for each % change in sales."""
    return pd.DataFrame({"Sales %": sales_changes,
                         "EPS %": [dcl_value * c for c in sales_changes]}).set_index("Sales %")


if __name__ == "__main__":
    p, v, q, fixed, interest = 50.0, 30.0, 10_000, 120_000.0, 30_000.0
    e = ebit(p, v, q, fixed)
    d_op = dol(p, v, q, fixed)
    d_fin = dfl(e, interest)
    d_comb = d_op * d_fin
    print("EBIT:", e, "| Break-even units:", breakeven_quantity(p, v, fixed))
    print("DOL:", round(d_op, 3), "DFL:", round(d_fin, 3), "DCL:", round(d_comb, 3))
    print(sensitivity(d_comb, [-0.15, -0.05, 0.05, 0.15]).round(3))
