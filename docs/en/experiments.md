# V3 and V4 Experiments

> Day 49 VegetationCover · primary evidence: [`reports/v3`](../../reports/v3/), runtime code and model registry. Audit date: 2 December 2026.

## Evidence-backed runs
V3 compares Residual U-Net with ASPP U-Net. `reports/v3/validation_model_selection.json` reports validation mIoU 0.7091173505 versus 0.6721932836; selection is **validation-only**, never test-driven. Histories `resunet_training_history.json` and `aspp_unet_training_history.json` preserve epoch records. `config.json` and `run_manifest.json` preserve execution parameters, lineage and hashes.

## V4 did not replace the winner
`reports/v4/validation_selection.json` shows `selected_epoch=0` and `fine_tuning_improved_validation=false`. V4 tried road-aware fine-tuning with LR 8e-5, 185 train patches per scene, and a 0.15 road-Tversky loss term. No improved checkpoint won; V3 initial weights remain selected at validation mIoU 0.709117. A separate V4 artifact hash exists in its model card: **do not substitute it** for the registered V3 checkpoint.

## Interpretation
The validation mIoU difference of 0.036924 concerns these particular configurations and this validation scheme, not general superiority. Previously inspected V2 test scenes were reused, although sampled patches differ. No new blind independent evaluation or Indonesian-region benchmark is available. Reported training curves are genuine archived experiment outputs.

[Back to index](README.md) · [Bahasa Indonesia](../id/experiments.md)
