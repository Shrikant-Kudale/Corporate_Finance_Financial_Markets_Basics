"""Day 01: Goals of Corporate Finance, Agency Problem & Corporate Governance."""
import statistics  # standard library: simple descriptive statistics


def value_per_share(equity_value, shares_outstanding):
    """Shareholder wealth is measured by the value of each share."""
    return equity_value / shares_outstanding


def wealth_effect(project_npv, shares_outstanding):
    """Change in value per share if a project with this NPV is accepted."""
    return project_npv / shares_outstanding


def agency_cost(value_if_aligned, value_actual):
    """Agency cost = value lost because managers deviate from owners' goals."""
    return value_if_aligned - value_actual


def executive_payoff(base_salary, bonus_pct, shares_owned, price_now, price_start):
    """Pay tied to the share price aligns managers with shareholders."""
    bonus = base_salary * bonus_pct if price_now > price_start else 0.0
    equity_gain = shares_owned * (price_now - price_start)
    return base_salary + bonus + equity_gain


def governance_score(independent_directors, board_size, ceo_is_chair,
                     audit_committee, insider_ownership_pct):
    """Return a 0-100 governance score built from four simple indicators."""
    independence = independent_directors / board_size    # share of outside directors
    chair_split = 0.0 if ceo_is_chair else 1.0            # CEO and Chair are different people
    audit = 1.0 if audit_committee else 0.0               # audit committee exists
    alignment = min(insider_ownership_pct / 10.0, 1.0)    # credit capped at 10% ownership
    weights = [0.35, 0.15, 0.20, 0.30]
    parts = [independence, chair_split, audit, alignment]
    return 100 * sum(w * p for w, p in zip(weights, parts))


if __name__ == "__main__":
    print("Value per share:", value_per_share(500_000_000, 25_000_000))
    print("Wealth effect of NPV 12m:", wealth_effect(12_000_000, 4_000_000))
    print("Agency cost:", agency_cost(520_000_000, 500_000_000))
    print("Executive payoff:", executive_payoff(300_000, 0.2, 10_000, 120.0, 100.0))
    firms = {
        "Firm A": governance_score(7, 10, False, True, 6.0),
        "Firm B": governance_score(3, 9, True, False, 1.0),
    }
    for name, score in firms.items():
        print(name, "governance score:", round(score, 1))
    print("Average score:", round(statistics.mean(firms.values()), 1))
