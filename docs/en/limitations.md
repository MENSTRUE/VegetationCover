# Limitations & Claim Boundaries

> Day 49 VegetationCover · primary evidence: [`reports/v3`](../../reports/v3/), runtime code and model registry. Audit date: 2 December 2026.

## Research
- Only 41 LandCover.ai v1 scenes from Polish aerial imagery. Spatial neighbors may correlate; geographic transfer is unproven.
- V2 test scenes were inspected earlier; V3's test is **exploratory reused-scene**, though patches differ. There is no fresh blind external test.
- Road has exploratory IoU 0.499374; error rates differ by class.
- No verified georeferenced area calculation, NDVI, confidence calibration, completed distribution-license audit, or Indonesian imagery evaluation.

## Engineering
- Non-overlap 384-pixel tiling may produce seams. Class decision is argmax without uncertainty calibration.
- Synchronous model inference with a runtime lock; a single measured latency is not an SLA. No accounts, rate limiting, durable storage, distributed tracing or public cloud deployment.
- UI local demo works; automated export-button QA, load testing and security review are incomplete.

## Claim boundaries
Supported: “V3 performs five-class RGB land-cover inference and displays pixel composition.” Unsupported: “22.68% woodland area of a region”, “91% accuracy in Indonesia”, “80% mIoU attained”, “production-ready”, or “70.7% blind-test result”.

[Back to index](README.md) · [Bahasa Indonesia](../id/limitations.md)
