"""Day 26: Efficient Market Hypothesis (Weak, Semi-Strong & Strong Forms)."""
import math
import numpy as np


def lag1_autocorrelation(returns):
    """Correlation between today's and yesterday's return."""
    r = np.asarray(returns, dtype=float)
    return float(np.corrcoef(r[:-1], r[1:])[0, 1])


def autocorrelation_z(rho, n_obs):
    """Approximate z-statistic under the null of no autocorrelation."""
    return rho * math.sqrt(n_obs)


def weak_form_holds(returns, z_critical=1.96):
    """True if we cannot reject 'no predictable pattern' at about 5%."""
    z = autocorrelation_z(lag1_autocorrelation(returns), len(returns))
    return abs(z) < z_critical, z


def market_model(stock_returns, market_returns):
    """Estimate alpha and beta by least squares over the estimation window."""
    beta, alpha = np.polyfit(np.asarray(market_returns), np.asarray(stock_returns), 1)
    return float(alpha), float(beta)


def abnormal_returns(stock_returns, market_returns, alpha, beta):
    """Actual return minus the return the market model predicts."""
    return np.asarray(stock_returns) - (alpha + beta * np.asarray(market_returns))


if __name__ == "__main__":
    rng = np.random.default_rng(42)
    mkt = rng.normal(0.0004, 0.01, 130)
    stk = 0.0002 + 1.2 * mkt + rng.normal(0, 0.006, 130)
    ok, z = weak_form_holds(stk[:120])
    print("Weak form consistent:", ok, "| z =", round(z, 2))
    a, b = market_model(stk[:120], mkt[:120])
    print("Alpha:", round(a, 5), "Beta:", round(b, 3))
    event_stock = stk[120:].copy()
    event_stock[0] += 0.03                       # good news arrives on event day 0
    ar = abnormal_returns(event_stock, mkt[120:], a, b)
    car = np.cumsum(ar)
    print("AR  :", np.round(ar, 4))
    print("CAR :", np.round(car, 4))
    print("Semi-strong pattern: CAR jumps on day 0 then stays roughly flat")
