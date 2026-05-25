from fastapi import APIRouter
from app.services.portfolio_service import portfolio_summary, portfolio_positions

router = APIRouter(prefix="/portfolio", tags=["portfolio"])

@router.get("/summary")
def summary(portfolio_id: str = "FO_MAIN"):
    return portfolio_summary(portfolio_id)

@router.get("/holdings")
def holdings(portfolio_id: str = "FO_MAIN"):
    return portfolio_positions(portfolio_id).to_dict(orient="records")
