# Evaluation, Errors, and Claims

> Day 49 VegetationCover · primary evidence: [`reports/v3`](../../reports/v3/), runtime code and model registry. Audit date: 2 December 2026.

## Original V3 metrics
| Metric | Validation (420 tiles) | Exploratory reused-scene test (420 tiles) |
|---|---:|---:|
| mIoU | 0.709117 | 0.707347 |
| mDice | 0.823523 | 0.821607 |
| Pixel accuracy | 0.908093 | 0.914814 |

| Class | Val IoU | Exploratory IoU |
|---|---:|---:|
| background | 0.862543 | 0.888766 |
| building | 0.655701 | 0.686641 |
| woodland | 0.856493 | 0.788559 |
| water | 0.604239 | 0.673396 |
| road | 0.566611 | 0.499374 |

Sources: `reports/v3/model_card.json`, `heldout_exploratory_metrics.json`. Both include pixel-level 5×5 confusion matrices. Road is weakest in the exploratory set; class confusion and image-domain differences need investigation with real paired imagery. The 22.68% woodland shown in one web screenshot is not mIoU. Its 11.255-second run is one measurement, not a throughput benchmark.

## Scientific status
Validation alone selects models. V2's test scenes had already been inspected, so V3 test values are **not blind**. No quantified transfer to Indonesia, area calibration, confidence calibration, or externally measured accuracy is available. Deeper error analysis requires source-authorized images and masks.

[Back to index](README.md) · [Bahasa Indonesia](../id/evaluation.md)
