from __future__ import annotations

from datetime import date
from app.services.portfolio_service import portfolio_summary
from app.services.risk_service import risk_summary
from app.services.signal_service import daily_signals
from app.services.data_loader import load_macro, load_policy
from app.economics.macro import infer_macro_regime


def daily_brief(portfolio_id: str = "FO_MAIN"):
    p = portfolio_summary(portfolio_id)
    r = risk_summary(portfolio_id)
    m = infer_macro_regime(load_macro())
    signals = daily_signals()
    alerts = []
    if r["risk_level"] != "Controlled":
        alerts.append(f"Concentration risk is {r['risk_level']} with top position weight {r['top_position_weight']:.1%}.")
    if r["daily_var_95_pct"] < -0.02:
        alerts.append("Daily VaR is above tolerance threshold.")
    if not alerts:
        alerts.append("No critical alert detected with current synthetic dataset.")
    pos_momentum = [s["asset_id"] for s in signals if s["momentum_signal"] == "Positive"][:3]
    neg_momentum = [s["asset_id"] for s in signals if s["momentum_signal"] == "Negative"][:3]
    return {
        "title": "Family Office Quant Daily Brief",
        "date": str(date.today()),
        "portfolio_snapshot": p,
        "risk_snapshot": r,
        "macro_regime": m,
        "top_positive_momentum": pos_momentum,
        "top_negative_momentum": neg_momentum,
        "alerts": alerts,
        "recommended_actions": [
            "Review concentration and liquidity before any new allocation.",
            "Prioritize scenario analysis before increasing illiquid exposure.",
            "Use signals as decision support, not automatic execution.",
            "Log every recommendation and compare ex-post outcomes after 30 and 90 days."
        ]
    }


def daily_brief_text(portfolio_id: str = "FO_MAIN") -> str:
    brief = daily_brief(portfolio_id)
    p = brief["portfolio_snapshot"]
    r = brief["risk_snapshot"]
    m = brief["macro_regime"]
    lines = [
        f"{brief['title']} | {brief['date']}",
        "",
        "1) Executive Summary",
        f"- Portfolio value: USD {p['portfolio_value']:,.2f}",
        f"- Risk level: {r['risk_level']}",
        f"- Macro regime: {m['macro_regime']}",
        "",
        "2) Portfolio Snapshot",
        f"- Cash percentage: {p.get('cash_percentage', 0):.2%}",
        f"- Number of positions: {p.get('num_positions', 'n/a')}",
        "",
        "3) Risk Snapshot",
        f"- Daily VaR 95%: {r['daily_var_95_pct']:.2%}",
        f"- Daily CVaR 95%: {r['daily_cvar_95_pct']:.2%}",
        f"- Top position weight: {r['top_position_weight']:.2%}",
        "",
        "4) Macro Interpretation",
        f"- Investment implication: {m['investment_implication']}",
        "",
        "5) Top Signals",
        f"- Positive momentum: {', '.join(brief['top_positive_momentum']) or 'None'}",
        f"- Negative momentum: {', '.join(brief['top_negative_momentum']) or 'None'}",
        "",
        "6) Alerts",
    ]
    lines.extend([f"- {alert}" for alert in brief["alerts"]])
    lines.extend(["", "7) Recommended Actions"])
    lines.extend([f"- {action}" for action in brief["recommended_actions"]])
    lines.extend(["", "Human approval required before capital allocation or trade execution."])
    return "\n".join(lines)


def policy_summary() -> dict:
    df = load_policy()
    return {
        "rules": df.to_dict(orient="records"),
        "interpretation": "These policy rules should constrain allocation, risk taking and automated recommendations."
    }
