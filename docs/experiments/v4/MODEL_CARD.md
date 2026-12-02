# Model Card — V4

# Day49 VegetationCover V4 — Technical report (English)

LandCover.ai v1, 41 paired scenes, original seed-42 29/6/6 scene split. Original V3 ResUNet checkpoint SHA256 `0e517e6e509a14cba0a8fd315e83c235c8d4562a891c3818590b62759748fb83` loaded and fine-tuned on road-focused train-only patches with weighted CE + Dice + road Tversky loss. **Five-class validation mean IoU alone** chooses the champion; validation/test tile coordinates are V3-identical.

**Measured:** selected epoch 0 (epoch 0 means V3 retained), validation mIoU `0.709117`, reused-scene exploratory test mIoU `0.707347`, road IoU `0.499374`. See `reports/final_metrics_exploratory.json` for complete confusion matrix and per-class metrics.

**Caution:** same previously inspected V2/V3 test scenes; not a blind independent test or full-orthophoto benchmark, nor NDVI or evidence of generalization to new regions. 80% mIoU is an aspiration and never guaranteed.

**Recovery:** SHA256 `58baefd1b09d48e61fe50d6759ee6965b38a195540e142523688ae8e1c017002`; `torch.load(...,weights_only=True)` of a trusted artifact, `StrongUNet('resunet',32)`, exact state_dict, NCHW RGB 384x384 [0,1], five output logits -> per-pixel argmax. Retain notebook, model checkpoint, run_manifest, provenance hashes and a secondary backup.
