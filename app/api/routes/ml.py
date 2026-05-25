from fastapi import APIRouter
from app.ml.return_model import train_return_model

router = APIRouter(prefix="/ml", tags=["machine-learning"])

@router.post("/train-return-model")
def train(target_asset: str = "SPY"):
    return train_return_model(target_asset)
