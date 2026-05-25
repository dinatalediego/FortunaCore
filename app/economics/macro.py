import pandas as pd


def infer_macro_regime(macro: pd.DataFrame) -> dict:
    latest = macro.sort_values("date").groupby(["country", "indicator"]).tail(1)
    pivot = latest.pivot(index="country", columns="indicator", values="value")
    us_inf = float(pivot.loc["US", "inflation_yoy"]) if "US" in pivot.index else None
    us_rate = float(pivot.loc["US", "policy_rate"]) if "US" in pivot.index else None
    pe_inf = float(pivot.loc["PE", "inflation_yoy"]) if "PE" in pivot.index else None
    pe_rate = float(pivot.loc["PE", "policy_rate"]) if "PE" in pivot.index else None

    if us_rate and us_rate > 4.0 and us_inf and us_inf > 2.5:
        regime = "restrictive_policy_disinflation"
        implication = "Favor cash, short-duration fixed income, quality assets, and careful risk budgeting."
    elif us_rate and us_rate < 3.0:
        regime = "easing_policy"
        implication = "Risk assets and long duration may benefit, but validate growth conditions."
    else:
        regime = "neutral_transition"
        implication = "Maintain balanced allocation and monitor inflation surprises."

    return {
        "macro_regime": regime,
        "us_inflation_yoy": us_inf,
        "us_policy_rate": us_rate,
        "peru_inflation_yoy": pe_inf,
        "peru_policy_rate": pe_rate,
        "investment_implication": implication,
    }
