from __future__ import annotations

import smtplib
from email.message import EmailMessage
from typing import Iterable

from app.core.config import settings


def _split_emails(value: str) -> list[str]:
    return [email.strip() for email in value.split(",") if email.strip()]


def smtp_status() -> dict:
    recipients = _split_emails(settings.alert_email_to)
    return {
        "smtp_enabled": settings.smtp_enabled,
        "smtp_host": settings.smtp_host,
        "smtp_port": settings.smtp_port,
        "smtp_use_tls": settings.smtp_use_tls,
        "smtp_user_configured": bool(settings.smtp_user),
        "smtp_password_configured": bool(settings.smtp_password),
        "smtp_from_email": settings.smtp_from_email or settings.smtp_user,
        "smtp_from_name": settings.smtp_from_name,
        "recipient_count": len(recipients),
        "recipients_preview": recipients,
        "ready": bool(settings.smtp_enabled and settings.smtp_user and settings.smtp_password and recipients),
    }


def send_email(subject: str, body: str, to_emails: Iterable[str] | None = None) -> dict:
    if not settings.smtp_enabled:
        return {"sent": False, "reason": "SMTP_ENABLED is false. Set SMTP_ENABLED=true in .env or Render environment variables."}

    recipients = list(to_emails) if to_emails is not None else _split_emails(settings.alert_email_to)
    recipients = [email.strip() for email in recipients if email and email.strip()]

    if not settings.smtp_user or not settings.smtp_password:
        raise ValueError("SMTP_USER and SMTP_PASSWORD are required.")
    if not recipients:
        raise ValueError("At least one recipient is required. Configure ALERT_EMAIL_TO or pass to_emails.")

    from_email = settings.smtp_from_email or settings.smtp_user
    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = f"{settings.smtp_from_name} <{from_email}>"
    msg["To"] = ", ".join(recipients)
    msg.set_content(body)

    with smtplib.SMTP(settings.smtp_host, settings.smtp_port, timeout=30) as server:
        if settings.smtp_use_tls:
            server.starttls()
        server.login(settings.smtp_user, settings.smtp_password)
        server.send_message(msg)

    return {"sent": True, "to": recipients, "subject": subject}
