from app.services.data_loader import load_prices, load_macro
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split


def build_features(target_asset="SPY"):
    prices = load_prices()
    pivot = prices.pivot(index="date", columns="asset_id", values="daily_return").sort_index()
    df = pd.DataFrame(index=pivot.index)
    df["target_next_21d"] = pivot[target_asset].rolling(21).sum().shift(-21)
    for col in pivot.columns:
        df[f"{col}_ret_21d"] = pivot[col].rolling(21).sum()
        df[f"{col}_vol_21d"] = pivot[col].rolling(21).std()
    df = df.dropna()
    X = df.drop(columns=["target_next_21d"])
    y = df["target_next_21d"]
    return X, y


def train_return_model(target_asset="SPY"):
    X, y = build_features(target_asset)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.25, shuffle=False)
    model = RandomForestRegressor(n_estimators=250, min_samples_leaf=8, random_state=42)
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    latest_pred = float(model.predict(X.tail(1))[0])
    return {
        "target_asset": target_asset,
        "model_type": "RandomForestRegressor",
        "mae": round(float(mean_absolute_error(y_test, pred)), 5),
        "r2": round(float(r2_score(y_test, pred)), 4),
        "latest_21d_return_forecast": round(latest_pred, 4),
        "feature_importance_top10": {str(k): float(v) for k, v in sorted(zip(X.columns, model.feature_importances_), key=lambda x: x[1], reverse=True)[:10]}
    }
