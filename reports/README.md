# Reports — bukti eksperimen, bukan klaim otomatis

`reports/v3/`: `run_manifest.json` (tanggal, environment, SHA, patch), `scene_split.json` (29/6/6), `source_pairs.json`, `input_inventory.json`, `tile_index.json`, `config.json`, training histories, `validation_model_selection.json`, `heldout_exploratory_metrics.json`, `model_card.json`, original `unclassified/plots/`. `reports/v4/`: config/lineage, `validation_selection.json`, metrics exploratory dan plot follow-up.

Champion V3 val mIoU 0.709117; V4 tidak memperbaiki dan memilih V3. Test V3 mIoU 0.707347 berasal dari reused V2 scenes; jangan label blind held-out. Per-class IoU dan confusion matrix tersedia pada JSON, tidak perlu membuat grafik fiktif. Nilai 22.68% screenshot ialah fraksi woodland di **satu gambar**. Baca [evaluation](../docs/id/evaluation.md) dan [audit](../docs/AUDIT_AND_QUALITY_GATE.md).
