# Day 49 — VegetationCover V3 (Bahasa Indonesia)

## Tujuan
Segmentasi semantik RGB menjadi background, building, woodland, water, road menggunakan LandCover.ai v1.
Ini bukan NDVI dan belum terbukti generalisasi di Indonesia.

## Sumber dan audit
Sumber: https://landcover.ai/ . Dataset Kaggle: `/kaggle/input/datasets/wafabila/vegetationcover-dataset`. 41 pasangan orthophoto/mask.
Lihat `reports/input_inventory.json` untuk ukuran/SHA-256, `reports/source_pairs.json` untuk pairing, dan `reports/scene_split.json` untuk split deterministik.
Tidak ada citra mentah yang diubah.

## Metode
Scene split 29 train / 6 val / 6 test (seed 42; sama dengan V2), sebelum patch. Sampling patch 384×384; training lebih sering mengambil kelas minoritas; validation/test sampling deterministik.
Dua arsitektur: Residual U-Net dan ASPP U-Net, trained from scratch. Class-weighted CE + soft Dice, AdamW, early stop.
Model dipilih hanya dari validation macro IoU; test **tidak dipakai** untuk memilih V3.

## Hasil riil
Champion: `resunet`; validation mIoU: **0.70912**; exploratory held-out mIoU: **0.70735**, Dice: **0.82161**, pixel accuracy: **0.91481**.
Target 80% mIoU tercapai: **BELUM**. Lihat metrik per kelas pada `reports/heldout_exploratory_metrics.json`.

## Batasan dan kejujuran evaluasi
**Hasil test V2 sebelumnya sudah diketahui.** V3 memakai scene test yang sama, tetapi sampling patch berbeda, sehingga perbandingan V2–V3 bersifat eksploratif dan bukan benchmark test independen baru.
Belum ada validasi lintas wilayah, dataset Indonesia, atau pengujian mosaik orthophoto penuh. Jangan mengklaim 80% bila angka mIoU kurang dari .80.

## Jalankan inference tanpa training ulang
1. Simpan `models/resunet_best_v3.pt` + notebook ini + `reports/run_manifest.json`.
2. Verifikasi SHA-256 yang tercatat pada `reports/run_manifest.json`.
3. Buat `StrongUNet(ckpt['architecture'], ckpt['model_width'])`, panggil `load_state_dict(ckpt['state_dict'])` dari checkpoint terpercaya.
4. RGB 384×384 → float CHW /255 → logits lima kelas → `argmax(1)`.
5. Untuk test baru, gunakan wilayah yang independen; jangan melakukan seleksi ulang pada test yang sama.

## Recovery
Backup `Day49_V3_Models_Reports_Docs.zip`. Cek ZIP CRC, checkpoint SHA-256, dan versi PyTorch di manifest. Pemulihan checkpoint tidak membutuhkan dataset original selama hanya melakukan inference pada citra baru.
