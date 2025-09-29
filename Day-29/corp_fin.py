"""Day 29: Corporate Risk Management - Foreign Exchange & Interest Rate Hedging."""
import pandas as pd


def forward_rate(spot, r_domestic, r_foreign, years=1.0):
    """Covered interest parity forward rate (domestic currency per foreign unit)."""
    return spot * ((1 + r_domestic) / (1 + r_foreign)) ** years


def forward_hedge(foreign_amount, forward):
    """Domestic proceeds locked in with a forward contract."""
    return foreign_amount * forward


def money_market_hedge(foreign_amount, spot, r_domestic, r_foreign, years=1.0):
    """Borrow foreign PV today, convert at spot, invest at home until receipt."""
    borrow_foreign = foreign_amount / (1 + r_foreign) ** years
    domestic_today = borrow_foreign * spot
    return domestic_today * (1 + r_domestic) ** years


def swap_net_receipt_fixed_payer(notional, fixed_rate, floating_rate, year_fraction=0.5):
    """Positive when floating exceeds fixed (fixed payer receives net)."""
    return notional * (floating_rate - fixed_rate) * year_fraction


def fra_settlement(notional, reference_rate, fra_rate, days, basis=360):
    """Cash settlement to the FRA buyer (borrower), discounted to start date."""
    tau = days / basis
    return notional * (reference_rate - fra_rate) * tau / (1 + reference_rate * tau)


def scenario_table(foreign_amount, forward, future_spots):
    """Compare unhedged and hedged domestic proceeds."""
    rows = [{"Future Spot": s, "Unhedged": foreign_amount * s,
             "Hedged": forward_hedge(foreign_amount, forward)} for s in future_spots]
    df = pd.DataFrame(rows).set_index("Future Spot")
    df["Hedge Gain/Loss"] = df["Hedged"] - df["Unhedged"]
    return df


if __name__ == "__main__":
    spot, r_inr, r_usd, usd_receivable = 85.0, 0.065, 0.045, 100_000
    fwd = forward_rate(spot, r_inr, r_usd)
    print("Forward rate:", round(fwd, 4))
    print("Forward hedge INR:", round(forward_hedge(usd_receivable, fwd), 2))
    print("Money-market hedge INR:", round(money_market_hedge(usd_receivable, spot, r_inr, r_usd), 2))
    print(scenario_table(usd_receivable, fwd, [80, 85, 90, 95]).round(0))
    print("Swap net (fixed 7%, floating 8%):", swap_net_receipt_fixed_payer(10_000_000, 0.07, 0.08))
    print("FRA settlement:", round(fra_settlement(5_000_000, 0.085, 0.080, 90), 2))
