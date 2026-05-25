from fastapi import APIRouter
from app.services.risk_service import risk_summary
from app.services.portfolio_service import portfolio_summary
from app.economics.scenarios import run_scenario

router = APIRouter(prefix="/risk", tags=["risk"])

@router.get("/summary")
def summary(portfolio_id: str = "FO_MAIN"):
    return risk_summary(portfolio_id)

@router.post("/scenario")
def scenario(scenario_name: str, portfolio_id: str = "FO_MAIN"):
    p = portfolio_summary(portfolio_id)
    return run_scenario(p["exposure_by_asset_class"], scenario_name)
