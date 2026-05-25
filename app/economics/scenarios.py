from typing import Dict

SHOCK_BETAS = {
    "rate_shock_up_100bps": {"Equity": -0.06, "Fixed Income": -0.035, "Commodity": 0.01, "Real Estate": -0.08, "Currency": 0.02},
    "recession": {"Equity": -0.18, "Fixed Income": 0.045, "Commodity": 0.03, "Real Estate": -0.12, "Currency": 0.03},
    "inflation_rebound": {"Equity": -0.08, "Fixed Income": -0.06, "Commodity": 0.08, "Real Estate": -0.04, "Currency": 0.02},
    "usd_pen_depreciation_10pct": {"Equity": -0.03, "Fixed Income": -0.01, "Commodity": 0.02, "Real Estate": -0.02, "Currency": 0.10},
    "inflation_shock": {"Equity": -0.08, "Fixed Income": -0.06, "Commodity": 0.08, "Real Estate": -0.04, "Currency": 0.02},
    "rate_cut": {"Equity": 0.06, "Fixed Income": 0.045, "Commodity": 0.00, "Real Estate": 0.05, "Currency": -0.01},
    "fx_devaluation": {"Equity": -0.03, "Fixed Income": -0.01, "Commodity": 0.02, "Real Estate": -0.02, "Currency": 0.10},
    "equity_crash": {"Equity": -0.25, "Fixed Income": 0.03, "Commodity": -0.02, "Real Estate": -0.10, "Currency": 0.02},
    "credit_spread_widening": {"Equity": -0.10, "Fixed Income": -0.05, "Commodity": -0.01, "Real Estate": -0.06, "Currency": 0.01},
}

ALIASES = {
    "rate_hike": "rate_shock_up_100bps",
    "inflation": "inflation_shock",
    "usd_devaluation": "fx_devaluation",
}


def run_scenario(exposure_by_asset_class: Dict[str, float], scenario_name: str):
    normalized = ALIASES.get(scenario_name, scenario_name)
    shocks = SHOCK_BETAS.get(normalized)
    if not shocks:
        raise ValueError(f"Unknown scenario: {scenario_name}. Available: {list(SHOCK_BETAS)}")
    impact = sum(exposure_by_asset_class.get(k, 0) * v for k, v in shocks.items())
    worst = sorted(shocks.items(), key=lambda kv: kv[1])[:2]
    best = sorted(shocks.items(), key=lambda kv: kv[1], reverse=True)[:2]
    return {
        "scenario": normalized,
        "estimated_portfolio_impact_pct": round(impact * 100, 2),
        "worst_affected_asset_classes": [x[0] for x in worst],
        "potential_hedges": [x[0] for x in best],
        "interpretation": "Impact estimated via simplified asset-class shock betas. Replace with historical/regression betas for production."
    }
