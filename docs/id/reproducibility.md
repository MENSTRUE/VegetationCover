# Reproducibility: inference dan training

> Day 49 VegetationCover · sumber utama: [`reports/v3`](../../reports/v3/), kode runtime, dan registry. Status audit: 2 Desember 2026.

## Jalur A — inference tanpa training ulang
1. Clone repo dan periksa commit di `git rev-parse HEAD`.
2. Cari checkpoint V3 lokal: `D:\porto\100 day\day 49\models\v3\resunet_best_v3.pt`. Jika kosong, pulihkan dari backup, lalu pastikan SHA-256 dalam `models/champion_registry_day49.json`.
3. Windows `cd backend; py -3.11 -m venv .venv; .\.venv\Scripts\python.exe -m pip install -r requirements.txt; .\.venv\Scripts\python.exe -m pytest -q; .\.venv\Scripts\python.exe check_real_checkpoint.py`.
4. Jalankan FastAPI loopback dan `npm ci && npm run dev` di frontend. Kirim citra RGB nyata dan simpan JSON/overlay sesuai izin lisensi.

## Jalur B — training penelitian (jika memang diperlukan)
1. Audit dataset dan mask: cocokkan input Kaggle, 41 scene, source_pairs dan scene_split seed 42. Jangan buat split baru dengan scene test lama lalu sebut test independen.
2. Notebook V3 berada di `notebooks/Day49_VegetationCover_V3_Executed.ipynb`; V4 adalah investigasi yang tidak meningkatkan validation.
3. Target environment tercatat dari V3 Kaggle: Python 3.13.16, PyTorch 2.11.0+cu130. Ini bukan pin lengkap dependencies. GPU/worker stochasticity bisa membuat hasil berbeda.
4. Simpan run manifest, training history, checkpoint SHA-256, plots, audit leakage dan metric val/test terpisah.

## Keterulangan dan manifest
Reproduksi pada environment Kaggle baru, pemulihan bobot ke laptop baru, dan checksum keseluruhan dataset **belum diuji**. Jangan mengklaim bitwise identical weights jika seed sama. Lihat `docs/id/recovery.md` untuk backup kedua.

[Kembali ke indeks](README.md) · [English](../en/reproducibility.md)
