"""Day 13: Systematic vs. Unsystematic Risk, Beta & Security Market Line (CAPM)."""
import numpy as np


def beta(asset_returns, market_returns):
    """Beta = Cov(asset, market) / Var(market)."""
    cov = np.cov(asset_returns, market_returns, ddof=1)[0, 1]
    return float(cov / np.var(market_returns, ddof=1))


def capm_return(risk_free, beta_value, market_return):
    """Required return on the Security Market Line."""
    return risk_free + beta_value * (market_return - risk_free)


def risk_decomposition(asset_returns, market_returns):
    """Split total variance into systematic and unsystematic parts."""
    b = beta(asset_returns, market_returns)
    total = float(np.var(asset_returns, ddof=1))
    systematic = b ** 2 * float(np.var(market_returns, ddof=1))
    unsystematic = total - systematic
    return {"beta": b, "total": total, "systematic": systematic,
            "unsystematic": unsystematic, "r_squared": systematic / total}


def alpha(expected_return, risk_free, beta_value, market_return):
    """Excess of forecast return over the CAPM requirement."""
    return expected_return - capm_return(risk_free, beta_value, market_return)


def classify_beta(b):
    """Plain-language label for a beta value."""
    if b > 1.1:
        return "aggressive (amplifies market moves)"
    return "defensive (dampens market moves)" if b < 0.9 else "market-like"


if __name__ == "__main__":
    mkt = np.array([0.02, -0.01, 0.03, 0.01, -0.02, 0.04])
    stk = np.array([0.03, -0.02, 0.05, 0.01, -0.04, 0.06])
    parts = risk_decomposition(stk, mkt)
    for key, value in parts.items():
        print(f"{key:>13}: {value:.5f}")
    print("Beta type:", classify_beta(parts["beta"]))
    rf, rm = 0.04, 0.10
    for b in (0.5, 1.0, 1.3):
        print(f"Beta {b}: required return {capm_return(rf, b, rm):.4f}")
    print("Alpha for beta 0.8, forecast 9%:", round(alpha(0.09, rf, 0.8, rm), 4))
