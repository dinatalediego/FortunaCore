from app.services.data_loader import load_prices
import pandas as pd


def daily_signals():
    prices = load_prices().sort_values(["asset_id","date"])
    out = []
    for asset, g in prices.groupby("asset_id"):
        g = g.copy()
        g["ret_21d"] = g["close_price"].pct_change(21)
        g["ret_63d"] = g["close_price"].pct_change(63)
        g["vol_21d"] = g["daily_return"].rolling(21).std() * (252 ** 0.5)
        row = g.tail(1).iloc[0]
        momentum = "Positive" if row["ret_63d"] > 0.03 else "Negative" if row["ret_63d"] < -0.03 else "Neutral"
        risk = "High vol" if row["vol_21d"] > 0.25 else "Normal vol"
        out.append({
            "asset_id": asset,
            "momentum_signal": momentum,
            "return_1m": round(float(row["ret_21d"]), 4),
            "return_3m": round(float(row["ret_63d"]), 4),
            "annualized_vol_1m": round(float(row["vol_21d"]), 4),
            "risk_signal": risk,
        })
    return out
