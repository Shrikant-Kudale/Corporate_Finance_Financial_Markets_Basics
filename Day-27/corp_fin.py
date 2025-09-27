"""Day 27: Basics of Derivatives - Forwards, Futures & Option Payoff Diagrams."""
import math
import numpy as np
import pandas as pd


def forward_price(spot, rate, years, dividend_yield=0.0):
    """No-arbitrage forward price with continuous compounding."""
    return spot * math.exp((rate - dividend_yield) * years)


def futures_pnl(entry_price, settle_price, contract_size, long=True):
    """Gain or loss on a futures position."""
    move = settle_price - entry_price
    return (move if long else -move) * contract_size


def call_payoff(spot_at_expiry, strike):
    """Payoff of a call option to the holder (vectorised)."""
    return np.maximum(np.asarray(spot_at_expiry, dtype=float) - strike, 0.0)


def put_payoff(spot_at_expiry, strike):
    """Payoff of a put option to the holder (vectorised)."""
    return np.maximum(strike - np.asarray(spot_at_expiry, dtype=float), 0.0)


def put_call_parity_gap(call, put, spot, strike, rate, years):
    """Should be about zero for European options without dividends."""
    return call - put - (spot - strike * math.exp(-rate * years))


def payoff_table(spots, strike, call_premium, put_premium):
    """Profit of four basic positions across terminal prices."""
    table = pd.DataFrame({"Spot": spots})
    table["Long Call"] = call_payoff(spots, strike) - call_premium
    table["Short Call"] = -table["Long Call"]
    table["Long Put"] = put_payoff(spots, strike) - put_premium
    table["Protective Put"] = (spots - spots[0]) + table["Long Put"]
    return table.set_index("Spot")


if __name__ == "__main__":
    print("Forward price:", round(forward_price(100, 0.06, 0.5), 4))
    print("Long futures P&L:", futures_pnl(100, 104, 50), "| Short:", futures_pnl(100, 104, 50, False))
    spots = np.arange(80, 121, 10)
    print(payoff_table(spots, 100, 4.0, 3.0).round(2))
    print("Call breakeven:", 100 + 4.0, "| Put breakeven:", 100 - 3.0)
    print("Parity gap:", round(put_call_parity_gap(8.5, 3.0, 100, 100, 0.06, 0.5), 4))
