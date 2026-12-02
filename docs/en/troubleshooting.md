# Troubleshooting and QA

> Day 49 VegetationCover · primary evidence: [`reports/v3`](../../reports/v3/), runtime code and model registry. Audit date: 2 December 2026.

## Common failures
| Symptom | Likely cause | Checks and action |
|---|---|---|
| `model_unavailable` | Missing/wrong weights, checksum or class mismatch | `Get-FileHash models/v3/resunet_best_v3.pt -Algorithm SHA256`; compare registry; run `backend/check_real_checkpoint.py` |
| API 503 | Model load failed | GET `/api/health`, inspect exact error and local file |
| Frontend cannot reach backend | Uvicorn off or wrong `VITE_API_URL` | Open `http://127.0.0.1:8000/api/health` and inspect frontend environment |
| 413/422/415 | File size, corrupt image, invalid MIME | Send RGB PNG/JPG/WEBP ≤12 MiB and decoded ≤16M pixels |
| pip installation interrupted | Cancelled download or dependency | Reuse the backend virtualenv, rerun `pip install -r requirements.txt` and `pip check`; no need to destroy env |
| Broken images/links | Wrong relative path | Run documentation QA from the provided package and inspect references |
| Pixel cover mistaken for hectares | No georeference | Do not convert to area without verified CRS and ground sample distance |

## Minimum QA
Previous user log: 4 pytest tests PASS, real checkpoint SHA-256 and synthetic diagnostic smoke test PASS; local true-image frontend inference observed. Still run `npm ci`, `npm run build`, real RGB API tests and manual export validation on the target device. No verified browser automation or production deployment.

[Back to index](README.md) · [Bahasa Indonesia](../id/troubleshooting.md)
