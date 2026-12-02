# Metodologi & preprocessing

> Day 49 VegetationCover · sumber utama: [`reports/v3`](../../reports/v3/), kode runtime, dan registry. Status audit: 2 Desember 2026.

## Tujuan eksperimen
Semantic segmentation RGB 5 kelas. Pertahankan pixel masks; jangan ubah menjadi image-level classification. Pipeline: audit image-mask -> split berdasarkan scene -> sampling patch 384 -> konversi RGB float32 /255 -> train/val -> pilih berdasarkan macro mIoU validation -> evaluasi eksploratif test -> simpan checkpoint dan manifest.

## Arsitektur
Kode runtime `backend/app/inference/model.py` mendefinisikan StrongUNet dengan ConvBlock residual (Conv-BN-SiLU dua lapis), skip projections, downsampling MaxPool, bottleneck, decoder bilinear + skip concatenation, dan head 1×1 ke 5 logits. `width=32` V3. ASPP U-Net menambahkan contextual ASPP rates 1,2,4 sebagai pembanding. Mask prediksi = argmax logits, bukan threshold probabilitas.

## Hiperparameter tercatat
`reports/v3/config.json`: seed 42, max epoch 45, patience 9, batch 6, workers 2, LR 0.0003, weight decay 0.0002, weighted CE 0.65 + Dice 0.35, balanced sampling fraction 0.65, candidate multiplier 5. Config di notebook adalah sumber eksekusi; reproduksi environment Kaggle 3.13.16 / PyTorch 2.11.0+cu130 tercatat manifest, bukan persyaratan runtime Windows 3.11.

## Inference aplikasi vs training
Aplikasi melakukan EXIF transpose, RGB, tiling non-overlap, edge padding tile parsial, BCHW float32 /255, logits argmax, lalu menghitung fraksi pixel. Tiling tidak mempunyai stitching blending; garis tile dapat memengaruhi hasil. 12 MiB/16 juta pixel/400 tiles limits. Histogram kelas bukan ukuran hektare dan confidence tidak dikalibrasi.

[Kembali ke indeks](README.md) · [English](../en/methodology.md)
