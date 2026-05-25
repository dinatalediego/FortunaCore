from functools import lru_cache
import pandas as pd
from app.core.config import settings


@lru_cache(maxsize=64)
def load_csv(name: str) -> pd.DataFrame:
    path = settings.data_dir / name
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")
    return pd.read_csv(path)


def load_assets():
    return load_csv("assets.csv")


def load_prices():
    df = load_csv("asset_prices.csv")
    df["date"] = pd.to_datetime(df["date"])
    return df


def load_holdings():
    df = load_csv("portfolio_holdings.csv")
    df["as_of_date"] = pd.to_datetime(df["as_of_date"])
    return df


def load_macro():
    df = load_csv("macro_indicators.csv")
    df["date"] = pd.to_datetime(df["date"])
    return df


def load_real_estate():
    return load_csv("real_estate_properties.csv")


def load_ab_test():
    return load_csv("ab_test_decision_support.csv")


def load_policy():
    return load_csv("family_office_policy.csv")


def load_decisions():
    df = load_csv("investment_decisions.csv")
    df["date"] = pd.to_datetime(df["date"])
    return df


def load_scenario_templates():
    return load_csv("scenario_templates.csv")
