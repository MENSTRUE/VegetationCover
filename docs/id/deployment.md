# Instalasi, deploy dan security

> Day 49 VegetationCover · sumber utama: [`reports/v3`](../../reports/v3/), kode runtime, dan registry. Status audit: 2 Desember 2026.

## Status deployment
Aplikasi lokal Windows sudah menjalankan inference V3 pada citra nyata; **belum ada URL deployment publik** dan tidak ada audit production. Jangan menjalankan `--host 0.0.0.0` tanpa reverse proxy, auth, TLS, firewall dan rate limits.

## Setup minimal (PowerShell)
```powershell
cd "D:\porto\100 day\day 49\backend"
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe check_real_checkpoint.py
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```
Terminal kedua: `cd "D:\porto\100 day\day 49\frontend"; npm ci; npm run build; npm run dev`.

## Variabel lingkungan
`DAY49_MODEL_PATH`, `DAY49_REGISTRY_PATH`, `DAY49_CORS_ORIGINS`, `DAY49_MAX_UPLOAD_BYTES` (default 12582912), `DAY49_MAX_PIXELS` (16000000), `DAY49_MAX_TILES` (400); `VITE_API_URL` untuk frontend. Jangan simpan token di Git.

## Checklist sebelum publikasi
Pemulihan checkpoint aman, model license, data license, TLS+auth+quota, rate limiting, PII policy, observability dan load tests, dependency security scanning, export QA, proteksi upload serta CORS harus PASS. Saat audit semua item readiness publik tersebut **belum terverifikasi**.

[Kembali ke indeks](README.md) · [English](../en/deployment.md)
