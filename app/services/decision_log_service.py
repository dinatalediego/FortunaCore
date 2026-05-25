from __future__ import annotations

import csv
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from uuid import uuid4

from app.core.config import settings

LOG_FILE = settings.log_dir / "recommendation_log.csv"
FIELDS = [
    "timestamp_utc", "recommendation_id", "source", "title", "action", "confidence", "requires_human_approval", "notes"
]


def log_recommendation(source: str, title: str, action: str, confidence: float = 0.70, notes: str = "") -> dict[str, Any]:
    settings.log_dir.mkdir(parents=True, exist_ok=True)
    exists = LOG_FILE.exists()
    row = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "recommendation_id": f"REC-{uuid4().hex[:10].upper()}",
        "source": source,
        "title": title,
        "action": action,
        "confidence": confidence,
        "requires_human_approval": True,
        "notes": notes,
    }
    with LOG_FILE.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if not exists:
            writer.writeheader()
        writer.writerow(row)
    return row


def read_recommendation_log(limit: int = 50) -> list[dict[str, Any]]:
    if not LOG_FILE.exists():
        return []
    with LOG_FILE.open("r", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return rows[-limit:][::-1]
