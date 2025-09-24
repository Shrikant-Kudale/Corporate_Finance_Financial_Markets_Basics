"""Day 24: Accounts Receivable Credit Policy & Cash Budgeting Basics."""
import pandas as pd


def discount_cost_simple(discount, discount_days, net_days):
    """Approximate annual cost of forgoing a cash discount."""
    return discount / (1 - discount) * 365 / (net_days - discount_days)


def discount_cost_effective(discount, discount_days, net_days):
    """Compounded (effective) annual cost of forgoing the discount."""
    return (1 + discount / (1 - discount)) ** (365 / (net_days - discount_days)) - 1


def credit_policy_benefit(old_sales, new_sales, old_dso, new_dso, var_cost_ratio,
                          carrying_rate, old_bad_pct, new_bad_pct):
    """Incremental annual profit from moving to a looser credit policy."""
    extra_margin = (new_sales - old_sales) * (1 - var_cost_ratio)
    ar_old = old_sales * old_dso / 365
    ar_new = new_sales * new_dso / 365
    carrying = carrying_rate * var_cost_ratio * (ar_new - ar_old)   # finance variable cost only
    bad_debt = new_sales * new_bad_pct - old_sales * old_bad_pct
    return extra_margin - carrying - bad_debt


def cash_budget(sales, purchases, expenses, opening_cash, min_cash, collect_now=0.4):
    """Monthly budget; sales[0] is the prior month, later entries are budget months."""
    rows, cash = [], opening_cash
    for i in range(1, len(sales)):
        collections = collect_now * sales[i] + (1 - collect_now) * sales[i - 1]
        disbursements = purchases[i - 1] + expenses[i - 1]
        ending = cash + collections - disbursements
        borrow = max(min_cash - ending, 0.0)
        rows.append({"Month": i, "Beginning": cash, "Collections": collections,
                     "Disbursements": disbursements, "Borrowing": borrow,
                     "Ending": ending + borrow})
        cash = ending + borrow
    return pd.DataFrame(rows).set_index("Month")


if __name__ == "__main__":
    print("2/10 net 30 simple:", round(discount_cost_simple(0.02, 10, 30), 4))
    print("2/10 net 30 effective:", round(discount_cost_effective(0.02, 10, 30), 4))
    gain = credit_policy_benefit(10_000_000, 11_000_000, 30, 45, 0.70, 0.10, 0.01, 0.02)
    print("Incremental benefit of looser credit:", round(gain, 2))
    budget = cash_budget([300, 320, 350, 280], [200, 230, 190], [60, 60, 60], 40, 30)
    print(budget.round(1))
