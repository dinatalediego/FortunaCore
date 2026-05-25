from fastapi import APIRouter
from app.services.data_loader import load_prices
from app.economics.risk import compute_returns_matrix
from app.economics.allocation import mean_variance_optimize, risk_parity_proxy

router = APIRouter(prefix="/allocation", tags=["allocation"])

@router.post("/optimize")
def optimize(risk_aversion: float = 6.0, max_weight: float = 0.45):
    returns = compute_returns_matrix(load_prices())
    return mean_variance_optimize(returns, risk_aversion=risk_aversion, max_weight=max_weight)

@router.get("/risk-parity")
def risk_parity():
    returns = compute_returns_matrix(load_prices())
    return risk_parity_proxy(returns)
