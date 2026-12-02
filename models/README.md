# Models — champion dan registry

**Sumber kebenaran:** `champion_registry_day49.json`, `reports/v3/run_manifest.json`, `docs/id/model_card.md` dan file bobot lokal terverifikasi. Champion **V3 Residual U-Net / StrongUNet resunet width32**. Checkpoint `models/v3/resunet_best_v3.pt` (26,450,681 byte menurut manifest) SHA-256 `0e517e6e509a14cba0a8fd315e83c235c8d4562a891c3818590b62759748fb83`. File biner ini **tidak berada di public GitHub**; `.gitignore` menghindari push `.pt`. Jangan ganti dengan V4 atau model pretrained acak.

## Kontrak
RGB RGB 3 channel, BCHW float32 /255, tile384, lima logits dan argmax label `background`, `building`, `woodland`, `water`, `road`. Service memverifikasi SHA, metadata architecture dan class order, lalu `load_state_dict(strict=True)`. Val mIoU 0.709117, test exploratory reused-scene 0.707347, blind test tidak dilakukan.

## Cara pulih
Cari checkpoint di D: lokal atau backup pribadi; jika perlu gunakan artefak Kaggle owner `/kaggle/input/datasets/wafabila/v3-vegetation-cover/models/resunet_best_v3.pt` hanya bila akses tersedia. **Belum ada URL unduhan publik resmi yang diverifikasi.** Gunakan `Get-FileHash .\models\v3\resunet_best_v3.pt -Algorithm SHA256`, lalu `cd backend; .\.venv\Scripts\python.exe check_real_checkpoint.py`. Jangan training ulang bila file hash benar tersedia. Lisensi redistribusi weight perlu ditinjau.

Referensi rinci: [ID](../docs/id/model_card.md), [EN](../docs/en/model_card.md), [Recovery](../docs/id/recovery.md).
