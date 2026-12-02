# Model Card — V3 Residual U-Net

> Day 49 VegetationCover · primary evidence: [`reports/v3`](../../reports/v3/), runtime code and model registry. Audit date: 2 December 2026.

## Identity and scope
Five-class aerial RGB semantic segmentation research champion. PyTorch `StrongUNet('resunet', width=32)` yields five pixelwise logits. Intended for experimental image interpretation, not regulatory mapping, NDVI, certified canopy cover, or safety-critical applications.

## Inputs, outputs, preprocessing
RGB 3-channel tile 384×384, float32 [0,1], BCHW. The API adjusts EXIF orientation and edge-pads incomplete tiles. Predicted class IDs use argmax of five logits. Ordered names: background, building, woodland, water, road. Output includes colored mask, overlay, pixel fractions, latency and verified hash. Woodland is class 2 pixel fraction, not land area in real-world units; confidence is not calibrated.

## Origin and checksum
Produced by executed `notebooks/Day49_VegetationCover_V3_Executed.ipynb`, LandCover.ai v1 41-scene subset, seed 42. Checkpoint `models/v3/resunet_best_v3.pt`, 26,450,681 bytes in V3 manifest, SHA-256 `0e517e6e509a14cba0a8fd315e83c235c8d4562a891c3818590b62759748fb83`; verified in the user's Windows smoke test. **Not hosted in the public Git repository**. Restore from a verified personal backup or access-controlled owner Kaggle artifact. No direct public weight-download link has been authenticated.

## Performance and limitations
Validation mIoU 0.709117 and mDice 0.823523; reused-scene exploratory test mIoU 0.707347 and mDice 0.821607. Blind external test **NOT PERFORMED**. Domain shift, spatial correlation, downstream use bias, uncalibrated confidence, and upstream image rights require review. Runtime rejects mismatched hash, class mapping or state dict.

## Run
```powershell
cd backend
.\.venv\Scripts\python.exe check_real_checkpoint.py
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```
The synthetic smoke-test image verifies code execution only, not segmentation quality.

[Back to index](README.md) · [Bahasa Indonesia](../id/model_card.md)
