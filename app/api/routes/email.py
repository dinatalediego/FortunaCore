from fastapi import APIRouter
from pydantic import BaseModel, EmailStr

from app.services.email_service import send_email, smtp_status

router = APIRouter(prefix="/email", tags=["email"])


class TestEmailRequest(BaseModel):
    to_emails: list[EmailStr] | None = None
    subject: str = "Test - Family Office Quant Intelligence API"
    body: str = "SMTP test from the Family Office Quant Intelligence API."


@router.get("/smtp-status")
def get_smtp_status():
    return smtp_status()


@router.post("/test")
def send_test_email(payload: TestEmailRequest):
    return send_email(subject=payload.subject, body=payload.body, to_emails=payload.to_emails)
