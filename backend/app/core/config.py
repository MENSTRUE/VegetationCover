from pathlib import Path
import os
ROOT=Path(__file__).resolve().parents[3]
MODEL_PATH=Path(os.environ.get('DAY49_MODEL_PATH',str(ROOT/'models/v3/resunet_best_v3.pt')))
REGISTRY_PATH=Path(os.environ.get('DAY49_REGISTRY_PATH',str(ROOT/'models/champion_registry_day49.json')))
ALLOWED_ORIGINS=[s.strip() for s in os.environ.get('DAY49_CORS_ORIGINS','http://localhost:5173,http://127.0.0.1:5173').split(',') if s.strip()]
MAX_UPLOAD_BYTES=int(os.environ.get('DAY49_MAX_UPLOAD_BYTES',12*1024*1024))
MAX_PIXELS=int(os.environ.get('DAY49_MAX_PIXELS',16000000))
MAX_TILES=int(os.environ.get('DAY49_MAX_TILES',400))
