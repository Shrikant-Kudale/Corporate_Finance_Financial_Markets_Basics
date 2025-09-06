"""Day 06: Loan Amortization Schedules & Equal Monthly Installment (EMI) Math."""
import pandas as pd


def emi(principal, annual_rate, months):
    """Level monthly payment for an amortising loan (annual_rate as decimal)."""
    r = annual_rate / 12
    if r == 0:
        return principal / months
    factor = (1 + r) ** months
    return principal * r * factor / (factor - 1)


def amortization_schedule(principal, annual_rate, months):
    """Month-by-month split into interest and principal."""
    payment = emi(principal, annual_rate, months)
    balance = principal
    rows = []
    for m in range(1, months + 1):
        interest = balance * annual_rate / 12
        principal_paid = payment - interest
        balance = max(balance - principal_paid, 0.0)
        rows.append({"Month": m, "Payment": payment, "Interest": interest,
                     "Principal": principal_paid, "Balance": balance})
    return pd.DataFrame(rows).set_index("Month")


def months_with_prepayment(principal, annual_rate, base_months, extra):
    """Months needed if an extra amount is paid every month."""
    payment = emi(principal, annual_rate, base_months) + extra
    balance, months = principal, 0
    while balance > 0.005 and months < 1000:
        balance = balance * (1 + annual_rate / 12) - payment
        months += 1
    return months


if __name__ == "__main__":
    loan, rate, n = 500_000, 0.09, 60
    schedule = amortization_schedule(loan, rate, n)
    print("EMI:", round(emi(loan, rate, n), 2))
    print("Total interest:", round(schedule["Interest"].sum(), 2))
    print(schedule.head(3).round(2))
    print(schedule.tail(1).round(2))
    fast = months_with_prepayment(loan, rate, n, 2_000)
    print("Months with 2,000 extra per month:", fast, "(saved", n - fast, ")")
