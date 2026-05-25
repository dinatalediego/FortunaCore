import numpy as np
import pandas as pd
from scipy.optimize import minimize


def mean_variance_optimize(returns: pd.DataFrame, risk_aversion: float = 6.0, min_weight: float = 0.0, max_weight: float = 0.45):
    """Simple institutional-friendly constrained optimization.
    Maximize mean return - risk_aversion * variance.
    """
    mu = returns.mean().values * 252
    cov = returns.cov().values * 252
    n = len(mu)
    x0 = np.ones(n) / n
    bounds = [(min_weight, max_weight) for _ in range(n)]
    constraints = ({"type": "eq", "fun": lambda w: np.sum(w) - 1})

    def objective(w):
        ret = w @ mu
        var = w @ cov @ w
        return -(ret - risk_aversion * var)

    result = minimize(objective, x0, bounds=bounds, constraints=constraints, method="SLSQP")
    if not result.success:
        raise RuntimeError(result.message)
    weights = pd.Series(result.x, index=returns.columns).sort_values(ascending=False)
    exp_ret = float(result.x @ mu)
    exp_vol = float(np.sqrt(result.x @ cov @ result.x))
    sharpe = float(exp_ret / exp_vol) if exp_vol else 0.0
    return {"weights": {str(k): float(v) for k, v in weights.to_dict().items()}, "expected_return": exp_ret, "expected_volatility": exp_vol, "expected_sharpe": sharpe}


def risk_parity_proxy(returns: pd.DataFrame):
    vol = returns.std() * np.sqrt(252)
    inv_vol = 1 / vol.replace(0, np.nan)
    weights = (inv_vol / inv_vol.sum()).fillna(0)
    return {str(k): float(v) for k, v in weights.sort_values(ascending=False).to_dict().items()}
