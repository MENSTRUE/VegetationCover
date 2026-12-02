# Dataset card — LandCover.ai v1

{
  "dataset": "LandCover.ai v1",
  "source_url": "https://landcover.ai/",
  "paper": "Boguszewski et al., CVPRW 2021",
  "input": "/kaggle/input/datasets/wafabila/vegetationcover-dataset",
  "source_mode": "directory",
  "scene_count": 41,
  "class_ids": {
    "0": "background",
    "1": "building",
    "2": "woodland",
    "3": "water",
    "4": "road"
  },
  "source_pairs": "reports/source_pairs.json",
  "provenance": "reports/input_inventory.json",
  "license": "Verify distribution-specific license before re-sharing original imagery",
  "limitations": [
    "Polish aerial RGB imagery",
    "spatially adjacent scenes may correlate",
    "subset of available patch locations used"
  ]
}