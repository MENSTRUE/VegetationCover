# Evaluasi, kesalahan, dan klaim

> Day 49 VegetationCover · sumber utama: [`reports/v3`](../../reports/v3/), kode runtime, dan registry. Status audit: 2 Desember 2026.

## Hasil V3 resmi dari JSON
| Metrik | Validation (420 tiles) | Test eksploratif reused-scene (420 tiles) |
|---|---:|---:|
| mIoU | 0.709117 | 0.707347 |
| mDice | 0.823523 | 0.821607 |
| Pixel accuracy | 0.908093 | 0.914814 |

| Kelas | Val IoU | Exploratory IoU |
|---|---:|---:|
| background | 0.862543 | 0.888766 |
| building | 0.655701 | 0.686641 |
| woodland | 0.856493 | 0.788559 |
| water | 0.604239 | 0.673396 |
| road | 0.566611 | 0.499374 |

Sumber: `reports/v3/model_card.json`, `heldout_exploratory_metrics.json`; confusion matrix pixel-level berupa matriks 5×5 di JSON tersebut. Performa jalan paling lemah pada test eksploratif; campur-aduk kelas atau perbedaan tampilan lokasi harus diteliti menggunakan citra dan ground truth yang diizinkan. Persentase woodland 22,68% pada screenshot aplikasi bukan mIoU. Nilai 11,255 detik adalah contoh satu inferensi, bukan benchmark throughput yang terulang.

## Status penelitian
Val digunakan untuk pemilihan. Test scenes V2 telah diketahui; tidak boleh disebut blind test. Tidak ada evaluasi Indonesia, peta skala meter, confidence calibration, atau jaminan akurasi lingkungan baru. Analisis kesalahan lebih terperinci memerlukan pairing predictions dan masks berizin, bukan angka rekaan.

[Kembali ke indeks](README.md) · [English](../en/evaluation.md)
