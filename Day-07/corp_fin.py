"""Day 07: Bond Fundamentals - Coupon Rate, Par Value, Discount/Premium Pricing."""
import numpy as np
import pandas as pd


def bond_price(face, coupon_rate, ytm, years, freq=1):
    """Present value of coupons plus principal (rates as decimals)."""
    n = int(years * freq)                     # number of coupon periods
    coupon = face * coupon_rate / freq
    y = ytm / freq
    if y == 0:
        return coupon * n + face
    pv_coupons = coupon * (1 - (1 + y) ** -n) / y
    pv_face = face / (1 + y) ** n
    return pv_coupons + pv_face


def zero_coupon_price(face, ytm, years):
    """A zero-coupon bond only repays face value at maturity."""
    return face / (1 + ytm) ** years


def pricing_status(price, face, tol=1e-6):
    """Classify the bond relative to par."""
    if abs(price - face) < tol:
        return "par"
    return "premium" if price > face else "discount"


def price_yield_table(face, coupon_rate, years, yields, freq=1):
    """Show the inverse price/yield relationship."""
    rows = []
    for y in yields:
        p = bond_price(face, coupon_rate, y, years, freq)
        rows.append({"YTM": round(float(y), 4), "Price": round(p, 2),
                     "Status": pricing_status(p, face)})
    return pd.DataFrame(rows)


if __name__ == "__main__":
    p = bond_price(1000, 0.08, 0.10, 5)
    print("Annual 8% bond at 10% yield:", round(p, 2), pricing_status(p, 1000))
    ps = bond_price(1000, 0.08, 0.10, 5, freq=2)
    print("Semiannual version:", round(ps, 2))
    print("Zero-coupon (5y, 10%):", round(zero_coupon_price(1000, 0.10, 5), 2))
    print(price_yield_table(1000, 0.08, 5, np.arange(0.04, 0.121, 0.02)))
