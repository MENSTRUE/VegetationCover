# Backend — FastAPI inference service

## Arsitektur
`app/main.py` memasang lifespan predictor load dan endpoint `/api/health`, `/api/model`, `/api/predict`. `app/core/config.py` membaca `DAY49_MODEL_PATH`, `DAY49_REGISTRY_PATH`, `DAY49_CORS_ORIGINS`, limits. `app/inference/model.py` berisi StrongUNet resunet/aspp; `app/services/predictor.py` melaksanakan SHA256 gate, strict state_dict, penanganan gambar, tiling 384 dan output base64 PNG.

## HTTP Contract
`POST /api/predict` multipart field `file` PNG/JPEG/WEBP maksimum 12 MiB, 16M pixel, 400 tiles. 413 oversized, 415 MIME tak sesuai, 422 gambar invalid, 503 model unavailable. Response `filename`, `width`, `height`, `inference_ms`, `classes`, `coverage_percent`, `vegetation_percent`, `model_sha256`, `mask_png_base64`, `overlay_png_base64`, `method`, `confidence_calibrated`, `tile_size`. `GET /api/health` status model dan `GET /api/model` metadata. Mask berwarna, bukan raw kelas integer geospasial.

## Setup dan tests Windows
```powershell
cd backend
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe check_real_checkpoint.py
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```
4 pytest PASS dan checkpoint SHA/synthetic smoke PASS dari log pengguna. Smoke bukan validasi ketepatan gambar nyata. CORS loopback dan respons synchronous; tidak ada auth, rate limit atau penyimpanan permanen. Jangan public deploy tanpa hardening. Baca [Architecture](../docs/id/architecture.md), [Model card](../docs/id/model_card.md).
