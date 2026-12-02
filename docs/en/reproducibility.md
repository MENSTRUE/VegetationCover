# Reproducibility: Inference and Training

> Day 49 VegetationCover · primary evidence: [`reports/v3`](../../reports/v3/), runtime code and model registry. Audit date: 2 December 2026.

## Path A — inference without retraining
1. Clone the repository and record the exact commit with `git rev-parse HEAD`.
2. Locate local V3 checkpoint at `D:\porto\100 day\day 49\models\v3\resunet_best_v3.pt`; restore from verified backup if absent and check SHA-256 against `models/champion_registry_day49.json`.
3. On Windows: `cd backend; py -3.11 -m venv .venv; .\.venv\Scripts\python.exe -m pip install -r requirements.txt; .\.venv\Scripts\python.exe -m pytest -q; .\.venv\Scripts\python.exe check_real_checkpoint.py`.
4. Run FastAPI on loopback and `npm ci && npm run dev` in frontend; test a real RGB image and preserve permitted JSON and overlay evidence.

## Path B — research retraining (only if needed)
1. Audit the accessible Kaggle dataset and masks; reproduce the 41 paired scene IDs and seed-42 `source_pairs` / `scene_split`. Reused V2 test scenes must not be called a fresh independent test.
2. Executed V3 notebook: `notebooks/Day49_VegetationCover_V3_Executed.ipynb`. V4 is a non-improving follow-up.
3. V3 Kaggle run manifest records Python 3.13.16 and Torch 2.11.0+cu130, not a complete pinned environment. GPU behavior and stochastic workers can produce variation.
4. Export full run manifest, training histories, SHA-256 model files, original plots, leakage notes, and separate val/test metrics.

## Reproduction gaps
Fresh-environment Kaggle execution, restoring to a second PC, full raw dataset checksum and exact bitwise retraining remain **UNVERIFIED**. Do not assert identical training outcomes from seed alone. See `docs/en/recovery.md`.

[Back to index](README.md) · [Bahasa Indonesia](../id/reproducibility.md)
