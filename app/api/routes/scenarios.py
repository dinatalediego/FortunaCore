from fastapi import APIRouter
from app.services.data_loader import load_scenario_templates
from app.services.portfolio_service import portfolio_summary
from app.economics.scenarios import run_scenario

router = APIRouter(prefix="/scenarios", tags=["scenarios"])


@router.get("/templates")
def templates():
    return load_scenario_templates().to_dict(orient="records")


@router.post("/run")
def run(scenario_name: str, portfolio_id: str = "FO_MAIN"):
    p = portfolio_summary(portfolio_id)
    return run_scenario(p["exposure_by_asset_class"], scenario_name)
