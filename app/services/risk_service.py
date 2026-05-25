from app.services.data_loader import load_prices
from app.services.portfolio_service import portfolio_positions
from app.economics.risk import compute_returns_matrix, portfolio_daily_returns, historical_var, conditional_var, annualized_volatility, max_drawdown
import numpy as np


def risk_summary(portfolio_id: str = "FO_MAIN"):
    prices = load_prices()
    returns = compute_returns_matrix(prices)
    positions = portfolio_positions(portfolio_id)
    weights = dict(zip(positions["asset_id"], positions["weight"]))
    pr = portfolio_daily_returns(returns, weights)
    cumulative = (1 + pr).cumprod()
    total_value = positions["market_value"].sum()
    var_95 = historical_var(pr, .95)
    cvar_95 = conditional_var(pr, .95)
    concentration = float(positions["weight"].max())
    return {
        "portfolio_id": portfolio_id,
        "annualized_volatility": round(annualized_volatility(pr), 4),
        "daily_var_95_pct": round(var_95, 4),
        "daily_var_95_value": round(float(var_95 * total_value), 2),
        "daily_cvar_95_pct": round(cvar_95, 4),
        "max_drawdown": round(max_drawdown(cumulative), 4),
        "top_position_weight": round(concentration, 4),
        "risk_level": "High" if concentration > 0.35 else "Moderate" if concentration > 0.20 else "Controlled",
    }
