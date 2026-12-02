# Eksperimen V3 dan V4

> Day 49 VegetationCover · sumber utama: [`reports/v3`](../../reports/v3/), kode runtime, dan registry. Status audit: 2 Desember 2026.

## Ringkasan run berbasis artefak
V3 memiliki dua kandidat **Residual U-Net** dan **ASPP U-Net**. `reports/v3/validation_model_selection.json`: 0.7091173505 vs 0.6721932836 validation mIoU. Penetapan champion hanya berdasarkan validation; heldout tidak boleh dipakai memilih. `reports/v3/resunet_training_history.json`, `aspp_unet_training_history.json` berisi sejarah epoch; `config.json` dan `run_manifest.json` menyimpan konfigurasi, waktu, kelas, serta checksum.

## V4 bukan pengganti champion
`reports/v4/validation_selection.json`: `selected_epoch=0`, `fine_tuning_improved_validation=false`; V4 road-aware melakukan percobaan fine-tuning dengan LR 8e-5, per-scene patches train 185 dan loss road-Tversky 0.15, tetapi checkpoint pilihan tetap bobot V3 awal, validation mIoU 0.709117. `reports/v4/model_card.json` menyebut hash model artefak V4 berbeda; **jangan** menukar V4 dengan checkpoint utama V3.

## Perbandingan yang sah
Perbedaan mIoU 0.036924 antara kandidat V3 merupakan perbedaan *validation* pada prosedur yang dilaporkan, bukan bukti keunggulan universal. Data eksploratif memakai scene test yang sudah dilihat pada V2, meskipun patch berbeda. Blind independent test dan benchmark Indonesia tidak ada. Gambar training curves hanya visualisasi artefak asli, tidak menambah klaim baru.

[Kembali ke indeks](README.md) · [English](../en/experiments.md)
