from app.services.data_loader import load_assets, load_prices, load_holdings
import pandas as pd


def get_latest_prices():
    prices = load_prices()
    return prices.sort_values("date").groupby("asset_id").tail(1)[["asset_id", "close_price", "date"]]


def portfolio_positions(portfolio_id: str = "FO_MAIN"):
    holdings = load_holdings().query("portfolio_id == @portfolio_id")
    assets = load_assets()
    latest = get_latest_prices()
    df = holdings.merge(latest, on="asset_id", how="left").merge(assets, on="asset_id", how="left")
    df["market_value"] = df["quantity"] * df["close_price"]
    total = df["market_value"].sum()
    df["weight"] = df["market_value"] / total if total else 0
    return df


def portfolio_summary(portfolio_id: str = "FO_MAIN"):
    df = portfolio_positions(portfolio_id)
    total = float(df["market_value"].sum())
    exposure = {str(k): float(v) for k, v in df.groupby("asset_class")["market_value"].sum().div(total).sort_values(ascending=False).to_dict().items()}
    currency = {str(k): float(v) for k, v in df.groupby("currency")["market_value"].sum().div(total).sort_values(ascending=False).to_dict().items()}
    top = df.sort_values("weight", ascending=False).head(5)[["asset_id","asset_class","market_value","weight"]].copy()
    top["market_value"] = top["market_value"].astype(float)
    top["weight"] = top["weight"].astype(float)
    top = top.to_dict(orient="records")
    return {"portfolio_id": portfolio_id, "portfolio_value": round(total,2), "exposure_by_asset_class": exposure, "exposure_by_currency": currency, "top_positions": top}
