# Model card — V3 Residual U-Net

> Day 49 VegetationCover · sumber utama: [`reports/v3`](../../reports/v3/), kode runtime, dan registry. Status audit: 2 Desember 2026.

## Identity and intended use
Champion semantic segmentation five RGB aerial land-cover classes, research prototype. Architecture `StrongUNet('resunet', width=32)` with PyTorch; head has 5 logits. Avoid critical land management conclusions, definitive canopy estimates, and out-of-domain decision automation. Not NDVI.

## Input, output, processing
3-channel RGB; tiled 384×384, `float32`, range [0,1], BCHW. EXIF orientation respected; partial tiles edge-padded. Model logits are converted using per-pixel argmax. Output ordered classes `background`, `building`, `woodland`, `water`, `road`; service returns mask, overlay, pixel fractions, latency, checksum. Woodland = class ID 2, not georeferenced hectares. No confidence calibration.

## Model lineage and artifact
Produced by executed V3 notebook `notebooks/Day49_VegetationCover_V3_Executed.ipynb`, dataset LandCover.ai v1 subset of 41 scenes, seed 42. Checkpoint `models/v3/resunet_best_v3.pt` size 26,450,681 bytes per `reports/v3/run_manifest.json`, SHA-256 `0e517e6e509a14cba0a8fd315e83c235c8d4562a891c3818590b62759748fb83`. Hash verified on user's Windows environment during checkpoint smoke test. Not stored on public GitHub. Obtain from verified local backup or access-controlled Kaggle owner archive, not untrusted mirror. No public direct download URL has been verified.

## Quality and restrictions
Validation mIoU 0.709117, validation mDice 0.823523; reused-scene exploratory test mIoU 0.707347, mDice 0.821607. Blind external test: **NOT PERFORMED**. No calibrated confidence; spatial and geographic bias; license of weights derived from dataset distribution requires review before redistribution. Inference must refuse wrong SHA, class order, or state dict.

## Runtime recipe
```powershell
cd backend
.\.venv\Scripts\python.exe check_real_checkpoint.py
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```
The smoke test uses a synthetic diagnostic image solely to verify plumbing; do not claim prediction accuracy from that test.

[Kembali ke indeks](README.md) · [English](../en/model_card.md)
