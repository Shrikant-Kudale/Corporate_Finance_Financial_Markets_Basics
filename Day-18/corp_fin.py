"""Day 18: Capital Rationing, Mutually Exclusive Projects & Equivalent Annual Annuity."""
from itertools import combinations


def npv(rate, flows):
    """Net present value with flows[0] at time zero."""
    return sum(cf / (1 + rate) ** t for t, cf in enumerate(flows))


def irr(flows, lo=-0.9, hi=10.0):
    """Bisection IRR for conventional (one sign change) cash flows."""
    for _ in range(300):
        mid = (lo + hi) / 2
        if npv(mid, flows) > 0:
            lo = mid                          # NPV still positive -> rate can go higher
        else:
            hi = mid
    return (lo + hi) / 2


def eaa(project_npv, rate, years):
    """Equivalent annual annuity of an NPV over `years`."""
    return project_npv * rate / (1 - (1 + rate) ** -years)


def profitability_index(rate, flows):
    """PV of future inflows divided by the initial outlay."""
    return (npv(rate, flows) - flows[0]) / -flows[0]


def best_bundle(projects, budget):
    """Brute-force the highest-NPV combination within the budget."""
    best_set, best_npv = (), 0.0
    for size in range(1, len(projects) + 1):
        for combo in combinations(projects, size):
            cost = sum(projects[p]["cost"] for p in combo)
            value = sum(projects[p]["npv"] for p in combo)
            if cost <= budget and value > best_npv:
                best_set, best_npv = combo, value
    return best_set, best_npv


if __name__ == "__main__":
    r = 0.10
    a, b = [-100, 50, 50, 50], [-150, 45, 45, 45, 45, 45]
    for name, flows in (("A", a), ("B", b)):
        n_val = npv(r, flows)
        print(name, "NPV:", round(n_val, 2), "EAA:", round(eaa(n_val, r, len(flows) - 1), 2),
              "IRR:", round(irr(flows), 4), "PI:", round(profitability_index(r, flows), 3))
    pool = {"P1": {"cost": 60, "npv": 25}, "P2": {"cost": 50, "npv": 22},
            "P3": {"cost": 40, "npv": 15}}
    chosen, total = best_bundle(pool, 100)
    print("Best bundle under budget 100:", chosen, "total NPV:", total)
