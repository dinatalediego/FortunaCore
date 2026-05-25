from fastapi import APIRouter
from app.services.signal_service import daily_signals

router = APIRouter(prefix="/signals", tags=["signals"])

@router.get("/daily")
def daily():
    return daily_signals()
