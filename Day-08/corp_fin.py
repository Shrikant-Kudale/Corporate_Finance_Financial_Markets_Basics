"""Day 08: YTM, Current Yield & Interest Rate Risk (Duration Basics)."""


def bond_price(face, coupon_rate, y, years, freq=1):
    """Price from per-period cash flows."""
    n, c, r = int(years * freq), face * coupon_rate / freq, y / freq
    return sum(c / (1 + r) ** t for t in range(1, n + 1)) + face / (1 + r) ** n


def ytm(price, face, coupon_rate, years, freq=1):
    """Solve for yield by bisection (price falls as yield rises)."""
    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if bond_price(face, coupon_rate, mid, years, freq) > price:
            lo = mid                          # model price too high -> need higher yield
        else:
            hi = mid
        if hi - lo < 1e-12:
            break
    return (lo + hi) / 2


def current_yield(price, face, coupon_rate):
    """Annual coupon divided by current price."""
    return face * coupon_rate / price


def durations(face, coupon_rate, y, years, freq=1):
    """Return Macaulay duration, modified duration and convexity (in years)."""
    n, r = int(years * freq), y / freq
    flows = [(t, face * coupon_rate / freq + (face if t == n else 0.0)) for t in range(1, n + 1)]
    pvs = [(t, cf / (1 + r) ** t) for t, cf in flows]
    price = sum(pv for _, pv in pvs)
    mac = sum(t * pv for t, pv in pvs) / price / freq
    convexity = sum(t * (t + 1) * pv for t, pv in pvs) / (price * (1 + r) ** 2 * freq ** 2)
    return mac, mac / (1 + r), convexity


def price_change(mod_dur, convexity, dy):
    """Approximate percentage price change for a yield change dy."""
    return -mod_dur * dy + 0.5 * convexity * dy ** 2


if __name__ == "__main__":
    market = 925.0
    y = ytm(market, 1000, 0.08, 5)
    print("YTM:", round(y * 100, 3), "%  Current yield:", round(current_yield(market, 1000, 0.08) * 100, 3), "%")
    mac, mod, conv = durations(1000, 0.08, y, 5)
    print("Macaulay:", round(mac, 3), "Modified:", round(mod, 3), "Convexity:", round(conv, 3))
    approx = price_change(mod, conv, 0.01)
    exact = bond_price(1000, 0.08, y + 0.01, 5) / market - 1
    print("Approx change for +1%:", round(approx * 100, 3), "% | exact:", round(exact * 100, 3), "%")
