"""Day 21: Dividend Policy - Payout Ratios, Stock Splits, Buybacks & Clientele Effect."""


def payout_ratio(dividends, net_income):
    """Share of earnings paid out as dividends."""
    return dividends / net_income


def retention_ratio(dividends, net_income):
    """Share of earnings reinvested in the business."""
    return 1 - payout_ratio(dividends, net_income)


def dividend_per_share(total_dividends, shares):
    """Cash dividend received by each share."""
    return total_dividends / shares


def stock_split(shares, price, ratio):
    """A k-for-1 split multiplies shares by k and divides price by k."""
    return shares * ratio, price / ratio


def buyback(net_income, shares, price, cash_spent):
    """EPS effect of repurchasing shares at the market price."""
    repurchased = cash_spent / price
    new_shares = shares - repurchased
    return {"Repurchased": repurchased, "New Shares": new_shares,
            "EPS Before": net_income / shares, "EPS After": net_income / new_shares}


def after_tax_receipt(cash_return, tax_rate):
    """What an investor keeps from a dividend or capital gain."""
    return cash_return * (1 - tax_rate)


def preferred_policy(dividend_tax, capital_gains_tax):
    """Clientele logic: investors prefer the lower-taxed way of receiving cash."""
    if dividend_tax < capital_gains_tax:
        return "prefers dividends"
    return "prefers buybacks / retention" if dividend_tax > capital_gains_tax else "indifferent"


if __name__ == "__main__":
    ni, divs, shares = 200e6, 80e6, 50e6
    print("Payout:", payout_ratio(divs, ni), "Retention:", retention_ratio(divs, ni))
    print("DPS:", dividend_per_share(divs, shares))
    print("3-for-1 split:", stock_split(10e6, 150.0, 3))
    for key, value in buyback(ni, shares, 100.0, 100e6).items():
        print(f"{key:>11}: {value:,.2f}")
    print("Investor A (dividend tax 35%, gains 15%):", preferred_policy(0.35, 0.15))
    print("Investor B (dividend tax 0%, gains 15%): ", preferred_policy(0.0, 0.15))
    print("After-tax on 1,000 dividend at 35%:", after_tax_receipt(1000, 0.35))
