from app.services.portfolio_service import portfolio_summary
from app.services.risk_service import risk_summary
from app.ab_testing.analyzer import analyze_ab_test


def test_portfolio_summary():
    out = portfolio_summary()
    assert out["portfolio_value"] > 0
    assert "exposure_by_asset_class" in out


def test_risk_summary():
    out = risk_summary()
    assert "daily_var_95_pct" in out
    assert "max_drawdown" in out


def test_ab_test():
    out = analyze_ab_test()
    assert "p_value" in out
