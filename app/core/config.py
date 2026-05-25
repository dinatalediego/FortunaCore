from pathlib import Path
from pydantic import BaseModel
from dotenv import load_dotenv
import os

load_dotenv()


def _env_bool(name: str, default: bool = False) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "y", "on"}


class Settings(BaseModel):
    data_dir: Path = Path(os.getenv("DATA_DIR", "data/sample"))
    model_dir: Path = Path(os.getenv("MODEL_DIR", "outputs/models"))
    log_dir: Path = Path(os.getenv("LOG_DIR", "outputs/logs"))
    api_env: str = os.getenv("API_ENV", "local")

    smtp_enabled: bool = _env_bool("SMTP_ENABLED", False)
    smtp_host: str = os.getenv("SMTP_HOST", "smtp.gmail.com")
    smtp_port: int = int(os.getenv("SMTP_PORT", "587"))
    smtp_use_tls: bool = _env_bool("SMTP_USE_TLS", True)
    smtp_user: str | None = os.getenv("SMTP_USER")
    smtp_password: str | None = os.getenv("SMTP_PASSWORD")
    smtp_from_email: str | None = os.getenv("SMTP_FROM_EMAIL")
    smtp_from_name: str = os.getenv("SMTP_FROM_NAME", "Family Office Quant Bot")
    alert_email_to: str = os.getenv("ALERT_EMAIL_TO", "")
    smtp_test_recipient: str | None = os.getenv("SMTP_TEST_RECIPIENT")


settings = Settings()
settings.model_dir.mkdir(parents=True, exist_ok=True)
settings.log_dir.mkdir(parents=True, exist_ok=True)
