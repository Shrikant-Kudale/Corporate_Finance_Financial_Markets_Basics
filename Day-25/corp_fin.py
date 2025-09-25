"""Day 25: Money Markets vs. Capital Markets, Primary IPOs & Secondary Exchanges."""


def tbill_price(face, discount_rate, days):
    """T-bills are quoted on a 360-day bank discount basis."""
    return face * (1 - discount_rate * days / 360)


def bond_equivalent_yield(price, face, days):
    """Annualised yield on a 365-day basis, comparable with bonds."""
    return (face - price) / price * 365 / days


def ipo_summary(shares, offer_price, spread_pct, first_day_close):
    """Primary-market economics of an IPO."""
    gross = shares * offer_price
    fees = gross * spread_pct
    return {"Gross Proceeds": gross, "Underwriting Fees": fees,
            "Net Proceeds": gross - fees,
            "Underpricing %": (first_day_close / offer_price - 1) * 100,
            "Money Left On Table": (first_day_close - offer_price) * shares}


def bid_ask_spread(bid, ask):
    """Absolute and relative spread: a measure of liquidity."""
    spread = ask - bid
    return spread, spread / ((ask + bid) / 2)


def match_orders(bids, asks):
    """Match (price, qty) limit orders: highest bid vs lowest ask, midpoint price."""
    bids = sorted(bids, key=lambda o: -o[0])
    asks = sorted(asks, key=lambda o: o[0])
    trades = []
    while bids and asks and bids[0][0] >= asks[0][0]:
        qty = min(bids[0][1], asks[0][1])
        trades.append(((bids[0][0] + asks[0][0]) / 2, qty))
        bids[0] = (bids[0][0], bids[0][1] - qty)
        asks[0] = (asks[0][0], asks[0][1] - qty)
        if bids[0][1] == 0:
            bids.pop(0)
        if asks and asks[0][1] == 0:
            asks.pop(0)
    return trades, bids, asks


if __name__ == "__main__":
    p = tbill_price(100_000, 0.05, 91)
    print("T-bill price:", round(p, 2), "| BEY:", round(bond_equivalent_yield(p, 100_000, 91), 4))
    for key, value in ipo_summary(10_000_000, 40.0, 0.05, 52.0).items():
        print(f"{key:>20}: {value:,.2f}")
    print("Spread (abs, %):", bid_ask_spread(99.80, 100.00))
    trades, left_bids, left_asks = match_orders([(100.2, 300), (99.9, 200)],
                                                [(100.0, 250), (100.3, 400)])
    print("Trades:", trades, "| Unfilled bids:", left_bids, "| Unfilled asks:", left_asks)
