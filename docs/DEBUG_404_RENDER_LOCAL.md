# Debug 404: local vs Render

## What usually happened
If `/portfolio/summary` works but `/email/smtp-status` returns 404, the server process is probably running an older version of the code. Restart Uvicorn from the folder that contains the updated `app/main.py`.

## Windows PowerShell reset

```powershell
# 1) Stop old uvicorn/python servers
Get-Process python -ErrorAction SilentlyContinue | Stop-Process -Force

# 2) Go to the real project root
cd C:\Users\User\Documents\support\work_off\family_office_quant_api\foffice_quant_api

# 3) Confirm that main.py includes email and reports routers
python -c "from app.main import app; print([r.path for r in app.routes if 'email' in r.path or 'reports' in r.path])"

# 4) Start server again
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Test local

```powershell
python scripts/smoke_test.py
python scripts/test_smtp.py
python scripts/send_daily_brief.py
```

## Test Render instead of localhost

```powershell
$env:BASE_URL="https://fortunacore.onrender.com"
python scripts/smoke_test.py
python scripts/test_smtp.py
python scripts/send_daily_brief.py
```

## Expected behavior when SMTP is not configured
`/email/test` and `/reports/send-daily-brief` should still return HTTP 200 with `sent: false`. That means the route exists, but SMTP is disabled.

## Expected behavior when SMTP is configured
`/email/smtp-status` should show `smtp_enabled: true` and `smtp_password_configured: true`.
