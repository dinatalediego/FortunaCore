# SMTP Setup Guide

Esta guía conecta el Quant Intelligence API con correo para enviar el Daily Quant Brief.

## 1. Copiar `.env.example` a `.env`

```bash
cp .env.example .env
```

En Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

## 2. Gmail personal

Activa verificación en 2 pasos en tu cuenta de Google. Luego crea un App Password para Mail.

Llena:

```env
SMTP_ENABLED=true
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USE_TLS=true
SMTP_USER=tu_correo@gmail.com
SMTP_PASSWORD=tu_app_password_de_16_caracteres_sin_espacios
SMTP_FROM_EMAIL=tu_correo@gmail.com
SMTP_FROM_NAME=Family Office Quant Bot
ALERT_EMAIL_TO=destino@gmail.com
```

Nunca uses tu contraseña normal de Gmail.

## 3. Probar configuración

Corre el servidor:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Revisa estado:

```text
GET /email/smtp-status
```

Envía test:

```text
POST /email/test
```

O con script:

```bash
python scripts/test_smtp.py
```

## 4. Enviar Daily Brief

```text
POST /reports/send-daily-brief
```

Payload opcional:

```json
{
  "portfolio_id": "FO_MAIN",
  "to_emails": ["destino@gmail.com"],
  "subject": "Daily Quant Brief - Family Office"
}
```

## 5. Render

En Render, agrega estas Environment Variables en el servicio:

```text
SMTP_ENABLED=true
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USE_TLS=true
SMTP_USER=tu_correo@gmail.com
SMTP_PASSWORD=tu_app_password
SMTP_FROM_EMAIL=tu_correo@gmail.com
SMTP_FROM_NAME=Family Office Quant Bot
ALERT_EMAIL_TO=destino@gmail.com
```

No subas `.env` a GitHub.

## 6. Errores comunes

### SMTPAuthenticationError

Causas típicas:

- Estás usando password normal, no App Password.
- No activaste verificación en 2 pasos.
- Copiaste el App Password con espacios.
- El administrador de Google Workspace bloqueó App Passwords.

### SMTP_ENABLED is false

Cambia:

```env
SMTP_ENABLED=true
```

### No recipients

Llena:

```env
ALERT_EMAIL_TO=correo1@gmail.com,correo2@gmail.com
```
