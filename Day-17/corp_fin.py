"""Day 17: Capital Budgeting - Estimating Incremental Operating Cash Flows."""
import pandas as pd


def operating_cash_flow(revenue, cash_costs, depreciation, tax_rate):
    """After-tax operating cash flow including the depreciation tax shield."""
    return (revenue - cash_costs - depreciation) * (1 - tax_rate) + depreciation


def initial_outlay(equipment, installation, nwc_investment):
    """Time-0 cash outflow (returned as a negative number)."""
    return -(equipment + installation + nwc_investment)


def terminal_cash_flow(salvage, book_value, tax_rate, nwc_recovered):
    """After-tax salvage proceeds plus recovery of working capital."""
    tax_on_gain = (salvage - book_value) * tax_rate
    return salvage - tax_on_gain + nwc_recovered


def npv(rate, flows):
    """Net present value; flows[0] occurs today."""
    return sum(cf / (1 + rate) ** t for t, cf in enumerate(flows))


def payback_period(flows):
    """Years until cumulative cash flow turns positive (None if never)."""
    cumulative = flows[0]
    for t in range(1, len(flows)):
        if cumulative + flows[t] >= 0:
            return t - 1 + (-cumulative) / flows[t]   # linear interpolation inside year t
        cumulative += flows[t]
    return None


def build_cash_flows(equipment, install, nwc, revenues, costs, tax_rate, salvage, years):
    """Assemble the full project cash flow vector with straight-line depreciation."""
    depreciation = (equipment + install) / years
    book_value = (equipment + install) - depreciation * years     # zero here
    flows = [initial_outlay(equipment, install, nwc)]
    for t in range(years):
        flows.append(operating_cash_flow(revenues[t], costs[t], depreciation, tax_rate))
    flows[-1] += terminal_cash_flow(salvage, book_value, tax_rate, nwc)
    return flows


if __name__ == "__main__":
    flows = build_cash_flows(900, 100, 50, [500, 520, 540, 560], [280, 285, 290, 295],
                             0.30, 60, 4)
    table = pd.DataFrame({"Year": range(len(flows)), "CashFlow": flows}).set_index("Year")
    print(table.round(1))
    print("NPV @ 10%:", round(npv(0.10, flows), 2))
    print("Payback (years):", round(payback_period(flows), 2))
