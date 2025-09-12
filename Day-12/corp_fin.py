"""Day 12: Portfolio Diversification, Covariance & Two-Asset Portfolio Variance."""
import math
import numpy as np


def covariance(a, b):
    """Sample covariance of two return series."""
    return float(np.cov(a, b, ddof=1)[0, 1])


def correlation(a, b):
    """Pearson correlation between two return series."""
    return float(np.corrcoef(a, b)[0, 1])


def portfolio_return(w_a, r_a, r_b):
    """Weighted average return of a two-asset portfolio."""
    return w_a * r_a + (1 - w_a) * r_b


def portfolio_variance(w_a, sigma_a, sigma_b, rho):
    """Two-asset portfolio variance (weights sum to 1)."""
    w_b = 1 - w_a
    return ((w_a * sigma_a) ** 2 + (w_b * sigma_b) ** 2
            + 2 * w_a * w_b * rho * sigma_a * sigma_b)


def min_variance_weight(sigma_a, sigma_b, rho):
    """Weight in asset A that minimises portfolio variance."""
    cov = rho * sigma_a * sigma_b
    return (sigma_b ** 2 - cov) / (sigma_a ** 2 + sigma_b ** 2 - 2 * cov)


def diversification_table(w_a, sigma_a, sigma_b, rhos):
    """Portfolio volatility for several correlations."""
    return {rho: math.sqrt(portfolio_variance(w_a, sigma_a, sigma_b, rho)) for rho in rhos}


if __name__ == "__main__":
    a = [0.02, 0.05, -0.01, 0.04, 0.03]
    b = [0.01, 0.03, 0.00, 0.02, 0.02]
    print("Cov:", round(covariance(a, b), 6), "Corr:", round(correlation(a, b), 3))
    s_a, s_b, rho = 0.20, 0.10, 0.30
    var = portfolio_variance(0.5, s_a, s_b, rho)
    print("Portfolio return:", portfolio_return(0.5, 0.12, 0.07))
    print("Portfolio volatility:", round(math.sqrt(var), 4))
    w = min_variance_weight(s_a, s_b, rho)
    print("Min-variance weight in A:", round(w, 4),
          "-> vol", round(math.sqrt(portfolio_variance(w, s_a, s_b, rho)), 4))
    for r, v in diversification_table(0.5, s_a, s_b, [1, 0.5, 0, -0.5, -1]).items():
        print(f"rho={r:>4}: vol={v:.4f}")
