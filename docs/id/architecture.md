# Arsitektur full-stack dan kontrak API

> Day 49 VegetationCover · sumber utama: [`reports/v3`](../../reports/v3/), kode runtime, dan registry. Status audit: 2 Desember 2026.

## Diagram
```mermaid
flowchart LR
 U[User RGB] --> F[React Vite localhost:5173]
 F -->|POST /api/predict multipart file| A[FastAPI localhost:8000]
 A --> V[Validate bytes, MIME, decoded format, size]
 V --> M[Residual U-Net V3: tiled RGB/255]
 M --> O[mask + overlay + pixel fractions]
 O -->|JSON base64 PNG| F
 R[Champion registry + local .pt] --> C[SHA256 + strict load_state_dict]
 C --> M
```

## Komponen nyata
Backend: `app/main.py` (lifespan loads model; routes `/api/health`, `/api/model`, `/api/predict`), `app/core/config.py` (environment), `app/inference/model.py` (StrongUNet), `app/services/predictor.py` (validasi, tiling, prediksi), `check_real_checkpoint.py`. Frontend: Vite React single page `src/pages/App.jsx`, `src/services/api.js`, `src/styles/main.css`; `VITE_API_URL` fallback `http://127.0.0.1:8000`.

## Kontrak dan risiko
`POST` menerima form-data `file`, MIME image/png/jpeg/webp, 12 MiB maksimum, 16M pixels dan 400 tiles; respons `filename,width,height,inference_ms,model_sha256,classes,coverage_percent,vegetation_percent,mask_png_base64,overlay_png_base64,method,confidence_calibrated,tile_size`. Error 413/415/422/503, `GET` health/status. CORS hanya localhost:5173 dan 127.0.0.1:5173 default. Tidak ada autentikasi, penyimpanan data persisten, atau service queue; respons base64 dapat besar. Penanganan trafik publik butuh engineering terpisah.

[Kembali ke indeks](README.md) · [English](../en/architecture.md)
