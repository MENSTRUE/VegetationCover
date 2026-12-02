# Day49 VegetationCover V4 — Laporan (Bahasa Indonesia)

Sumber: LandCover.ai v1, 41 scene. Split sebelum patch: 29 train/6 validation/6 test, seed 42.

## Metode
V3 ResUNet 6.6M parameter dimuat dari checkpoint asli SHA256 `0e517e6e509a14cba0a8fd315e83c235c8d4562a891c3818590b62759748fb83`, dilanjutkan fine-tuning dengan sampling train yang lebih fokus pada road, weighted CE + Dice + road Tversky. Pilih checkpoint **hanya berdasarkan validation mIoU**. Validation/test patch coordinates identik dengan V3.

## Hasil riil
Best epoch 0 (0 artinya tetap menggunakan V3), validation mIoU `0.709117`; reused-scene exploratory test mIoU `0.707347`; road IoU test `0.499374`. Target 80% merupakan aspirasi, bukan jaminan. Rincian `reports/final_metrics_exploratory.json`.

## Integritas klaim
Test scene sudah dilihat di V2/V3; evaluasi **bukan** pengujian independen dan tidak mengukur generalisasi lintas wilayah. Hasil full orthophoto belum diuji; tidak ada NDVI.

## Pemulihan tanpa training
Verifikasi SHA256 checkpoint `58baefd1b09d48e61fe50d6759ee6965b38a195540e142523688ae8e1c017002`, load hanya checkpoint tepercaya dengan `torch.load(path,map_location='cpu',weights_only=True)`, instantiate StrongUNet('resunet',32), `load_state_dict`. RGB 384 x 384 /255 -> logits 5 kelas -> argmax. Simpan notebook, `reports/run_manifest.json`, dan model. Data original hanya diperlukan untuk reproduksi training.
