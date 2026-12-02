# Model card — Day49 V3

# Day49 VegetationCover V3 — Technical research report

LandCover.ai v1, five RGB land-cover classes. 41 paired orthophotos. Seed-42 scene split 29/6/6, reused from V2. Increased 384-pixel patches, training-only class-aware sampling, weighted CE + Dice and two independent models: Residual U-Net and ASPP U-Net. Best validation mIoU selects the champion.

**Actual results:** champion `resunet`; val mIoU 0.70912; exploratory held-out mIoU 0.70735, Dice 0.82161, pixel accuracy 0.91481.

**Critical evaluation disclosure:** V2 test results had already been inspected, V3 reuses those same test *scenes* with different sampled patches. Thus V3 held-out is **exploratory rather than a fresh independent test**. No unbiased regional generalization claim. 80% mIoU is not promised. For actual performance inspect `reports/heldout_exploratory_metrics.json`.

**Recovery:** store notebook, `models/resunet_best_v3.pt`, `reports/run_manifest.json`; verify SHA-256. Instantiate StrongUNet from checkpoint metadata; restore with `torch.load(...,weights_only=True)` and `load_state_dict`. Input RGB [0,1] BCHW, dimensions 384x384. Output per-pixel class IDs. No full orthophoto stitching included. Source: https://landcover.ai/ .
