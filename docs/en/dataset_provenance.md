# Dataset Card & Provenance

> Day 49 VegetationCover · primary evidence: [`reports/v3`](../../reports/v3/), runtime code and model registry. Audit date: 2 December 2026.

## Identity and usage
LandCover.ai v1 from the LandCover.ai project, https://landcover.ai/, Boguszewski et al., CVPRW 2021. The V3 experiment uses **41 paired aerial RGB scenes and segmentation masks**, not necessarily the entire upstream corpus. Kaggle input: `/kaggle/input/datasets/wafabila/vegetationcover-dataset/sources/landcover.ai.v1`. Previously recorded local archive: `D:\porto\100 day\Environment_Datasets\Day49_Vegetation_Cover\landcover.ai.v1.zip`; live local existence and CRC have not been independently inspected here.

## Class IDs, sampling and split
0 background, 1 building, 2 woodland, 3 water, 4 road. Pair evidence lives in `reports/v3/source_pairs.json`. Scene-level seed-42 split: 29 train, 6 validation, 6 test; sampled tiles: 4,577/420/420 at 384×384 resolution. Class-aware training sampling favors IDs 1,3,4; do not apply the training sampling scheme to test. Trace scene identifiers using `reports/v3/scene_split.json`, `source_scene_stats.json`, `tile_index.json`, and `input_inventory.json`.

## Rights, integrity, and recovery
The **distribution-specific redistribution license is UNVERIFIED**, so do not rehost imagery without permission review. Original access date and dataset archive SHA-256 are not recorded publicly. Other locally noted tree-canopy archives were not demonstrated to be V3 labels. Recovery precedence: original local archive, independently verified second backup, accessible owner Kaggle dataset, then upstream with license review. Validate image-mask pairing and hashes before use. A second backup location is not evidenced.

## Leakage and representativeness
Spatially adjacent Polish aerial scenes may correlate and domain transfer is unknown. V2 test scenes had already been inspected: the V3 reused-scene test is **exploratory**, not a new blind test. This card does not certify a fresh machine-level audit of the raw images.

[Back to index](README.md) · [Bahasa Indonesia](../id/dataset_provenance.md)
