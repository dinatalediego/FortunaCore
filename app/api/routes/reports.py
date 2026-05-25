from fastapi import APIRouter
from pydantic import BaseModel, EmailStr

from app.services.report_service import daily_brief, daily_brief_text, policy_summary
from app.services.email_service import send_email
from app.services.decision_log_service import log_recommendation, read_recommendation_log

router = APIRouter(prefix="/reports", tags=["reports"])


class SendBriefRequest(BaseModel):
    portfolio_id: str = "FO_MAIN"
    to_emails: list[EmailStr] | None = None
    subject: str | None = None


@router.get("/daily-brief-text")
def get_daily_brief_text(portfolio_id: str = "FO_MAIN"):
    return {"portfolio_id": portfolio_id, "body": daily_brief_text(portfolio_id)}


@router.post("/send-daily-brief")
def send_daily_brief(payload: SendBriefRequest):
    subject = payload.subject or "Daily Quant Brief - Family Office"
    body = daily_brief_text(payload.portfolio_id)
    email_result = send_email(subject=subject, body=body, to_emails=payload.to_emails)
    log_row = log_recommendation(
        source="/reports/send-daily-brief",
        title="Daily Quant Brief sent",
        action="Review portfolio, risk, macro and signals before any allocation decision.",
        confidence=0.72,
        notes=f"Email sent: {email_result.get('sent')}"
    )
    return {"email": email_result, "log": log_row, "brief": daily_brief(payload.portfolio_id)}


@router.get("/policy")
def get_policy():
    return policy_summary()


@router.get("/recommendation-log")
def get_recommendation_log(limit: int = 50):
    return read_recommendation_log(limit=limit)
