# Methodology & Preprocessing

> Day 49 VegetationCover · primary evidence: [`reports/v3`](../../reports/v3/), runtime code and model registry. Audit date: 2 December 2026.

## Experimental goal
Five-class pixel-level RGB semantic segmentation—not image classification. Workflow: image-mask pairing audit -> scene-group split -> 384-pixel patch sampling -> RGB float32/255 -> train and validation -> selection by validation macro mIoU -> exploratory reused-scene evaluation -> checkpoint plus lineage manifest.

## Network structure
`backend/app/inference/model.py` implements StrongUNet with residual Conv-BN-SiLU blocks, projected skips, max pooling, a bottleneck, bilinear decoder with concatenated skips, and a five-logit 1×1 head. V3 width is 32. The ASPP U-Net comparison adds rates 1,2,4 to context aggregation. Pixel class index is the argmax of logits, without confidence calibration.

## Recorded configuration
`reports/v3/config.json`: seed 42, max 45 epochs, patience 9, batch 6, workers 2, LR 3e-4, weight decay 2e-4, 0.65 weighted cross-entropy + 0.35 Dice, balanced sampling fraction 0.65, candidate multiplier 5. The run manifest records Kaggle Python 3.13.16 and Torch 2.11.0+cu130; this is distinct from the user-verified Windows Python 3.11 backend runtime.

## Runtime-specific image path
The API honors EXIF rotation, converts to RGB, splits the original into non-overlapping tiles, pads partial tiles with edge pixels, normalizes BCHW to float32/255, and argmaxes five logits. There is no seam blending or georeferencing. Coverage is an image-pixel histogram, not hectares; returned confidence is explicitly uncalibrated.

[Back to index](README.md) · [Bahasa Indonesia](../id/methodology.md)
