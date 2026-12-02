# Full-stack Architecture & API Contract

> Day 49 VegetationCover · primary evidence: [`reports/v3`](../../reports/v3/), runtime code and model registry. Audit date: 2 December 2026.

## System diagram
```mermaid
flowchart LR
 U[RGB user image] --> F[React Vite 127.0.0.1:5173]
 F -->|POST /api/predict multipart file| A[FastAPI 127.0.0.1:8000]
 A --> V[MIME/bytes/decoded image limits]
 V --> M[V3 tiled RGB/255 Residual U-Net]
 M --> O[mask overlay class histogram]
 O -->|base64 PNG JSON| F
 R[registry and local weights] --> C[SHA256 and strict state_dict gate]
 C --> M
```

## Implemented modules
Backend `app/main.py` creates routes and startup loading. `app/core/config.py` reads environment settings. `app/inference/model.py` defines the U-Net. `app/services/predictor.py` loads verified weights and computes tiles, masks and overlays; `check_real_checkpoint.py` smoke tests. Frontend is a React/Vite single-page application using `src/pages/App.jsx`, `src/services/api.js` and CSS. The API URL defaults to `http://127.0.0.1:8000`, configurable with `VITE_API_URL`.

## Interface and security boundary
`POST /api/predict` receives multipart `file` (PNG/JPEG/WEBP; 12 MiB, max 16M pixels and 400 tiles). JSON fields: filename, dimensions, inference_ms, model_sha256, classes, coverage_percent, vegetation_percent, mask_png_base64, overlay_png_base64, method, confidence_calibrated, tile_size. HTTP 413,415,422,503 communicate common failures. `GET /api/health` and `/api/model` expose readiness. CORS defaults to loopback origins. There is no authentication, persistent image storage, or job queue; base64 payloads can be large. Public traffic needs a separate security review.

[Back to index](README.md) · [Bahasa Indonesia](../id/architecture.md)
