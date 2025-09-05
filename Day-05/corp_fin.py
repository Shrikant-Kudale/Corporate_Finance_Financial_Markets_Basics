"""Day 05: Free Cash Flow to Firm (FCFF) & Free Cash Flow to Equity (FCFE)."""
import pandas as pd


def fcff_from_ebit(ebit, tax_rate, depreciation, capex, delta_nwc):
    """Cash flow available to all capital providers."""
    return ebit * (1 - tax_rate) + depreciation - capex - delta_nwc


def fcff_from_net_income(net_income, depreciation, interest, tax_rate, capex, delta_nwc):
    """Same quantity, starting from net income (add back after-tax interest)."""
    return net_income + depreciation + interest * (1 - tax_rate) - capex - delta_nwc


def fcfe_from_fcff(fcff, interest, tax_rate, net_borrowing):
    """Equity holders get FCFF minus after-tax interest plus new debt raised."""
    return fcff - interest * (1 - tax_rate) + net_borrowing


def fcfe_direct(net_income, depreciation, capex, delta_nwc, net_borrowing):
    """Direct route from net income."""
    return net_income + depreciation - capex - delta_nwc + net_borrowing


def fcf_table(years, ebit, tax_rate, dep, capex, d_nwc, interest, net_borrowing):
    """Build a multi-year FCFF / FCFE table with pandas."""
    rows = []
    for i, year in enumerate(years):
        f = fcff_from_ebit(ebit[i], tax_rate, dep[i], capex[i], d_nwc[i])
        e = fcfe_from_fcff(f, interest[i], tax_rate, net_borrowing[i])
        rows.append({"Year": year, "FCFF": f, "FCFE": e})
    return pd.DataFrame(rows).set_index("Year")


if __name__ == "__main__":
    t = 0.25
    ebit, interest = 200.0, 20.0
    ni = (ebit - interest) * (1 - t)
    f1 = fcff_from_ebit(ebit, t, 40, 70, 15)
    f2 = fcff_from_net_income(ni, 40, interest, t, 70, 15)
    print("FCFF (EBIT route):", round(f1, 2), "| (NI route):", round(f2, 2))
    print("FCFE (from FCFF):", round(fcfe_from_fcff(f1, interest, t, 30), 2))
    print("FCFE (direct):   ", round(fcfe_direct(ni, 40, 70, 15, 30), 2))
    table = fcf_table([2026, 2027, 2028], [200, 220, 245], t, [40, 42, 45],
                      [70, 75, 80], [15, 16, 18], [20, 20, 19], [30, 10, 0])
    print(table.round(1))
