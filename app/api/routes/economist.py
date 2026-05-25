from fastapi import APIRouter
from pydantic import BaseModel
from app.services.report_service import daily_brief, daily_brief_text
from app.services.risk_service import risk_summary
from app.economics.macro import infer_macro_regime
from app.services.data_loader import load_macro, load_decisions
from app.services.decision_log_service import log_recommendation

router = APIRouter(prefix="/economist", tags=["economist-agent"])


class Question(BaseModel):
    question: str
    portfolio_id: str = "FO_MAIN"


@router.get("/daily-brief")
def brief(portfolio_id: str = "FO_MAIN"):
    return daily_brief(portfolio_id)


@router.get("/daily-brief-text")
def brief_text(portfolio_id: str = "FO_MAIN"):
    return {"body": daily_brief_text(portfolio_id)}


@router.get("/past-decisions")
def past_decisions(limit: int = 20):
    df = load_decisions().sort_values("date", ascending=False).head(limit)
    return df.to_dict(orient="records")


@router.post("/ask")
def ask(payload: Question):
    q = payload.question.lower()
    risk = risk_summary(payload.portfolio_id)
    macro = infer_macro_regime(load_macro())
    if "risk" in q or "riesgo" in q:
        answer = f"Main risk is {risk['risk_level']} concentration/market risk. Daily VaR 95% is {risk['daily_var_95_pct']:.2%}."
        action = "Review concentration, VaR and liquidity before any new allocation."
    elif "fixed income" in q or "bonos" in q or "renta fija" in q:
        answer = "Given the restrictive/disinflation macro regime, short-to-medium duration fixed income can be attractive, subject to liquidity needs."
        action = "Evaluate increasing short-to-medium duration fixed income within policy limits."
    elif "macro" in q:
        answer = f"Current regime: {macro['macro_regime']}. Implication: {macro['investment_implication']}"
        action = "Align allocation with current macro regime and scenario results."
    else:
        answer = "Use portfolio, risk, macro, allocation and scenario endpoints to support the decision. Human approval is required for capital allocation."
        action = "Run daily brief, scenario analysis and allocation optimization before deciding."
    log = log_recommendation(
        source="/economist/ask",
        title=payload.question[:80],
        action=action,
        confidence=0.72,
        notes=answer,
    )
    return {
        "question": payload.question,
        "answer": answer,
        "recommended_action": action,
        "confidence": 0.72,
        "requires_human_approval": True,
        "evidence": {"risk": risk, "macro": macro},
        "logged_recommendation": log,
    }
