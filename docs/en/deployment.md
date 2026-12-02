# Setup, Deployment and Security

> Day 49 VegetationCover · primary evidence: [`reports/v3`](../../reports/v3/), runtime code and model registry. Audit date: 2 December 2026.

## Deployment status
Local Windows inference has been observed on a real image, but there is **no verified public deployment URL**. Do not bind to `0.0.0.0` without a reviewed reverse proxy, authentication, TLS, firewall, and rate limits.

## Local PowerShell setup
```powershell
cd "D:\porto\100 day\day 49\backend"
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe check_real_checkpoint.py
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```
Second terminal: `cd "D:\porto\100 day\day 49\frontend"; npm ci; npm run build; npm run dev`.

## Environment variables
`DAY49_MODEL_PATH`, `DAY49_REGISTRY_PATH`, `DAY49_CORS_ORIGINS`, `DAY49_MAX_UPLOAD_BYTES` (default 12582912), `DAY49_MAX_PIXELS` (16000000), `DAY49_MAX_TILES` (400); frontend `VITE_API_URL`. Keep tokens out of Git.

## Public readiness gate
Model/data license rights, TLS/auth/rate limits, privacy policy, logging and load tests, dependency vulnerability scanning, upload threat review, CORS policy and export QA all need explicit PASS before public deployment; these controls are not verified in this audit.

[Back to index](README.md) · [Bahasa Indonesia](../id/deployment.md)
