# Family Office Quant Intelligence API v0.2

Starter kit end-to-end para un Robot Economista / Quant Intelligence API.

Incluye:

- FastAPI con documentación automática en `/docs`.
- Datasets sintéticos para portafolio, precios, macro, real estate, A/B testing, políticas y decisiones.
- Risk engine: VaR, CVaR, drawdown, concentración.
- Macro regime engine.
- Signals engine.
- Allocation engine.
- Scenario API.
- A/B Testing.
- Modelo ML básico para forecast de retorno.
- Economist Agent API.
- SMTP para enviar Daily Quant Brief.
- Logs de recomendaciones.
- Guías operativas.

## 1. Instalación local

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Abre:

```text
http://localhost:8000/docs
```

## 2. Smoke test

Con el servidor corriendo:

```bash
python scripts/smoke_test.py
```

## 3. SMTP

Copia `.env.example` a `.env` y llena SMTP.

```bash
cp .env.example .env
```

Guía completa:

```text
docs/SMTP_SETUP_GUIDE.md
```

Endpoints:

```http
GET  /email/smtp-status
POST /email/test
POST /reports/send-daily-brief
```

## 4. Rutina diaria

```text
GET  /portfolio/summary
GET  /risk/summary
GET  /macro/overview
GET  /signals/daily
GET  /economist/daily-brief
POST /reports/send-daily-brief
GET  /reports/recommendation-log
```

Ver:

```text
docs/DAILY_OPERATING_PLAYBOOK.md
```

## 5. Deploy en Render

Build command:

```bash
pip install -r requirements.txt
```

Start command:

```bash
uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

Agrega las Environment Variables del `.env.example` en Render.

## 6. Seguridad

- No subir `.env` a GitHub.
- No ejecutar trades desde la API.
- Toda recomendación requiere aprobación humana.
- Revisar logs en `/reports/recommendation-log`.

## 7. Documentación incluida

```text
docs/API_USAGE_GUIDE.md
docs/DAILY_OPERATING_PLAYBOOK.md
docs/DATASETS_GUIDE.md
docs/SMTP_SETUP_GUIDE.md
docs/PRODUCT_SPEC.md
```


## v0.2.1 hotfix: testing local vs Render

The scripts now accept `BASE_URL`. By default they test `http://localhost:8000`. To test Render:

```powershell
$env:BASE_URL="https://fortunacore.onrender.com"
python scripts/smoke_test.py
python scripts/test_smtp.py
python scripts/send_daily_brief.py
```

If an endpoint returns 404 locally but appears in Render root, restart the local Uvicorn process. See `docs/DEBUG_404_RENDER_LOCAL.md`.
