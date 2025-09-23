"""Day 23: Inventory Management - Economic Order Quantity (EOQ) & Reorder Point."""
import math
import statistics
import pandas as pd


def eoq(annual_demand, order_cost, holding_cost):
    """Order size that minimises total ordering plus holding cost."""
    return math.sqrt(2 * annual_demand * order_cost / holding_cost)


def total_cost(annual_demand, order_cost, holding_cost, order_qty):
    """Annual ordering cost plus annual holding cost for a given order size."""
    ordering = annual_demand / order_qty * order_cost
    holding = order_qty / 2 * holding_cost
    return ordering + holding


def orders_per_year(annual_demand, order_qty):
    """How many orders are placed in a year."""
    return annual_demand / order_qty


def safety_stock(z_score, daily_demand_sd, lead_time_days):
    """Buffer stock for demand variability during the lead time."""
    return z_score * daily_demand_sd * math.sqrt(lead_time_days)


def reorder_point(daily_demand, lead_time_days, safety=0.0):
    """Inventory level at which a new order should be placed."""
    return daily_demand * lead_time_days + safety


def cost_curve(annual_demand, order_cost, holding_cost, quantities):
    """Total cost for several order sizes (minimum is near EOQ)."""
    rows = [{"Q": q, "Total Cost": total_cost(annual_demand, order_cost, holding_cost, q)}
            for q in quantities]
    return pd.DataFrame(rows).set_index("Q")


if __name__ == "__main__":
    demand, s_cost, h_cost = 12_000, 50.0, 2.40
    q_star = eoq(demand, s_cost, h_cost)
    print("EOQ:", round(q_star, 1), "| Orders/year:", round(orders_per_year(demand, q_star), 2))
    print("Total cost at EOQ:", round(total_cost(demand, s_cost, h_cost, q_star), 2))
    sample = [38, 42, 40, 45, 35, 41, 39, 44]
    sd = statistics.stdev(sample)
    ss = safety_stock(1.65, sd, 9)
    print("Daily sd:", round(sd, 2), "| Safety stock:", round(ss, 1))
    print("Reorder point:", round(reorder_point(statistics.mean(sample), 9, ss), 1))
    print(cost_curve(demand, s_cost, h_cost, [300, 500, round(q_star), 900, 1200]).round(1))
