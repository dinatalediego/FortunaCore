from fastapi import APIRouter
from app.ab_testing.analyzer import analyze_ab_test

router = APIRouter(prefix="/ab-tests", tags=["ab-tests"])

@router.get("/decision-support")
def decision_support(metric: str = "converted"):
    return analyze_ab_test(metric)
