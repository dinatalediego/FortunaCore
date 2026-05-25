import numpy as np
import pandas as pd

TRADING_DAYS = 252

def compute_returns_matrix(prices: pd.DataFrame) -> pd.DataFrame:
    pivot = prices.pivot(index="date", columns="asset_id", values="close_price").sort_index()
    return pivot.pct_change().dropna()

def annualized_volatility(returns: pd.Series) -> float:
    return float(returns.std() * np.sqrt(TRADING_DAYS))

def historical_var(returns: pd.Series, confidence: float = 0.95) -> float:
    return float(np.quantile(returns.dropna(), 1-confidence))

def conditional_var(returns: pd.Series, confidence: float = 0.95) -> float:
    var = historical_var(returns, confidence)
    tail = returns[returns <= var]
    return float(tail.mean()) if len(tail) else var

def max_drawdown(cumulative_returns: pd.Series) -> float:
    running_max = cumulative_returns.cummax()
    drawdown = cumulative_returns / running_max - 1
    return float(drawdown.min())

def portfolio_daily_returns(returns: pd.DataFrame, weights: dict) -> pd.Series:
    aligned = returns[[a for a in weights if a in returns.columns]].copy()
    w = np.array([weights[a] for a in aligned.columns])
    return aligned.dot(w)
