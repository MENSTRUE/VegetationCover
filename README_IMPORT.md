# Day49 Full-Stack Additive Package (V3)

**Status:** code created; not yet executed with the user-provided checkpoint or on the user's Windows PC. No code has been pushed to GitHub. This archive contains **only new backend/frontend files**, so it respects the fixed root structure. The installer does not overwrite existing files or alter reports, notebook, checkpoint, README root or `.gitignore`.

## Install
Unzip alongside the existing project, then run the installer from the extracted package's `scripts/` folder. It detects existing destinations and refuses to overwrite them. Alternatively copy files manually under `backend/` and `frontend/`.

## Backend
- Source-of-truth: `models/champion_registry_day49.json` and `models/v3/resunet_best_v3.pt`.
- Verified architecture against executed V3 notebook: StrongUNet/ConvBlock with class order `background, building, woodland, water, road`, 0..1 RGB input.
- SHA256 of model file must match registry; loads state_dict with `torch.load(weights_only=True)`.
- Fails closed when model is missing/mismatched; `GET /api/health` reports actual status.
- Inference tiled with edge padding and per-pixel class predictions; returns colorized mask/overlay and pixel composition. Tile boundaries may create seams, and percent woodland is **not physical GIS area**.

## Run on Windows
```powershell
cd 'D:\porto\100 day\day 49\backend'
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
# another terminal
cd 'D:\porto\100 day\day 49\frontend'
npm install
npm run dev
```

Visit http://127.0.0.1:5173. Before Git commit, review code, API keys/secrets, and run backend smoke test with the real checkpoint. Commit suggestion `feat(day49): implement V3 inference API and connected segmentation UI`.
