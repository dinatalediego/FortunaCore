from fastapi import APIRouter
from app.services.data_loader import load_macro
from app.economics.macro import infer_macro_regime

router = APIRouter(prefix="/macro", tags=["macro"])

@router.get("/overview")
def overview():
    return infer_macro_regime(load_macro())

@router.get("/indicators")
def indicators(country: str | None = None):
    df = load_macro()
    if country:
        df = df[df["country"] == country.upper()]
    return df.sort_values("date").to_dict(orient="records")
