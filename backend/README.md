# Day 49 Backend — V3 Residual U-Net

FastAPI loads **only** `models/v3/resunet_best_v3.pt` after validating the SHA-256 in `models/champion_registry_day49.json`; class order, architecture and tensor state are verified. No fake inference when model is absent: `/api/predict` returns HTTP 503. Do not load untrusted PyTorch checkpoints.

## Endpoints
- `GET /api/health`: model readiness and diagnostic.
- `GET /api/model`: class order, color palette, checkpoint hash.
- `POST /api/predict`: multipart `file` PNG/JPEG/WEBP; outputs segmentation mask and overlay in base64 PNG, per-class pixel coverage and inference time.

## Setup (Windows PowerShell)
From `backend/` create venv, activate and install requirements. Run `uvicorn app.main:app --reload --host 127.0.0.1 --port 8000`. Use `pytest -q` to test API behavior. Model loading does not retrain anything.

## Scope, security and limitations
For local development only. Restricted CORS, file size, pixel and tile limits, no image retention. This is RGB pixel segmentation, not NDVI; image pixel proportions do not represent georeferenced area. Edge-padded tiling may produce seam artifacts. Evaluation benchmarks are not repeated in the API; confidence is not calibrated. Deployment behind HTTPS/reverse proxy and authentication requires separate work.
