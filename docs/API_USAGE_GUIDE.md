# API Usage Guide

## Endpoints principales

### Portfolio

```http
GET /portfolio/summary
GET /portfolio/holdings
```

### Risk

```http
GET /risk/summary
POST /risk/scenario?scenario_name=recession
```

### Macro

```http
GET /macro/overview
GET /macro/indicators
```

### Signals

```http
GET /signals/daily
```

### Allocation

```http
POST /allocation/optimize?risk_aversion=6&max_weight=0.45
GET /allocation/risk-parity
```

### Machine Learning

```http
POST /ml/train-return-model?target_asset=SPY
```

### A/B Testing

```http
GET /ab-tests/decision-support?metric=converted
```

### Economist Agent

```http
GET /economist/daily-brief
GET /economist/daily-brief-text
POST /economist/ask
```

Payload:

```json
{
  "question": "What is the main risk today?",
  "portfolio_id": "FO_MAIN"
}
```

### Email / SMTP

```http
GET /email/smtp-status
POST /email/test
POST /reports/send-daily-brief
```

### Logs

```http
GET /reports/recommendation-log
```

## Orden recomendado de uso

```text
portfolio → risk → macro → signals → scenarios → allocation → economist → email → log
```
