# Keterbatasan dan batas klaim

> Day 49 VegetationCover · sumber utama: [`reports/v3`](../../reports/v3/), kode runtime, dan registry. Status audit: 2 Desember 2026.

## Penelitian
- Hanya 41 scene LandCover.ai v1 dari wilayah Polandia. Mask dan scene yang berdekatan bisa berkorelasi spasial; generalisasi lintas daerah belum dibuktikan.
- Scene test V2 sudah pernah diamati: test V3 merupakan **exploratory reused-scene** meski patch sampling berbeda. Tidak ada blind external held-out test.
- Kelas `road` exploratory IoU 0.499374; confusion matrix menggambarkan kesulitan kelas yang tidak merata.
- Tidak tersedia bukti pemetaan bergeoreferensi, NDVI, confidence calibration, review dataset license lengkap, atau evaluasi Indonesia.

## Implementasi
- Non-overlap tiling 384 px berpotensi artefak seam; kelas inferensi dipilih argmax tanpa kalibrasi ketidakpastian.
- Backend sinkron CPU/GPU tunggal dengan lock; latensi satu contoh bukan SLA. Tidak ada user accounts, rate limiting, persistence, tracing, atau cloud pipeline.
- UI demo lokal berhasil; validitas tombol export secara otomatis, load test dan tes security belum selesai.

## Claim boundaries
Sah: “menjalankan inferensi RGB land-cover 5 kelas dengan V3 dan menampilkan komposisi piksel”. Tidak sah: “22,68% tutupan hutan suatu wilayah”, “akurasi 91% di Indonesia”, “model 80% mIoU”, “production-ready”, “blind-test 70,7%”.

[Kembali ke indeks](README.md) · [English](../en/limitations.md)
