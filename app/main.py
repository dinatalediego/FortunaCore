from fastapi import FastAPI
from app.api.routes import portfolio, risk, macro, signals, allocation, ml, ab_tests, economist, email, reports, scenarios

app = FastAPI(
    title="Family Office Quant Intelligence API",
    description="Starter API for portfolio, macro, risk, A/B testing, ML forecasts, SMTP reports and economist-agent decision support.",
    version="0.2.0"
)


@app.get("/")
def root():
    return {
        "name": "Family Office Quant Intelligence API",
        "status": "running",
        "version": "0.2.0",
        "docs": "/docs",
        "core_endpoints": [
            "/portfolio/summary",
            "/risk/summary",
            "/macro/overview",
            "/signals/daily",
            "/allocation/optimize",
            "/ab-tests/decision-support",
            "/ml/train-return-model",
            "/economist/daily-brief",
            "/email/smtp-status",
            "/reports/send-daily-brief",
            "/reports/recommendation-log",
            "/scenarios/templates",
        ]
    }


app.include_router(portfolio.router)
app.include_router(risk.router)
app.include_router(macro.router)
app.include_router(signals.router)
app.include_router(allocation.router)
app.include_router(ml.router)
app.include_router(ab_tests.router)
app.include_router(economist.router)
app.include_router(email.router)
app.include_router(reports.router)
app.include_router(scenarios.router)
