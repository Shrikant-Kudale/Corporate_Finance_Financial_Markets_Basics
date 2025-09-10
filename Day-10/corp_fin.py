"""Day 10: Relative Valuation Multiples - P/E, EV/EBITDA, P/B & PEG Ratios."""
import statistics
import pandas as pd


def enterprise_value(market_cap, debt, cash):
    """EV = equity value + debt - cash."""
    return market_cap + debt - cash


def multiples(price, eps, bvps, market_cap, debt, cash, ebitda, growth_pct):
    """Return a dict of common valuation multiples."""
    ev = enterprise_value(market_cap, debt, cash)
    pe = price / eps
    return {"P/E": pe, "P/B": price / bvps, "EV/EBITDA": ev / ebitda,
            "PEG": pe / growth_pct}


def peer_median(peers, key):
    """Median of one multiple across peers (robust to outliers)."""
    return statistics.median(p[key] for p in peers)


def implied_price_from_pe(peer_pe, eps):
    """Value per share if the target traded at the peer median P/E."""
    return peer_pe * eps


def implied_equity_from_ev(peer_ev_ebitda, ebitda, debt, cash):
    """Apply an enterprise multiple, then subtract net debt."""
    return peer_ev_ebitda * ebitda - (debt - cash)


if __name__ == "__main__":
    peers = [
        multiples(50, 3.0, 20, 5_000, 1_000, 300, 700, 12),
        multiples(80, 4.0, 25, 8_000, 1_500, 500, 1_000, 15),
        multiples(35, 2.5, 18, 3_500, 600, 200, 480, 10),
    ]
    table = pd.DataFrame(peers, index=["Peer A", "Peer B", "Peer C"])
    print(table.round(2))
    med_pe = peer_median(peers, "P/E")
    med_ev = peer_median(peers, "EV/EBITDA")
    print("Median P/E:", round(med_pe, 2), "| Median EV/EBITDA:", round(med_ev, 2))
    print("Implied price (EPS 2.8):", round(implied_price_from_pe(med_pe, 2.8), 2))
    print("Implied equity value:", round(implied_equity_from_ev(med_ev, 600, 900, 250), 1))
