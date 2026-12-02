# Backup & disaster recovery runbook

> Day 49 VegetationCover · sumber utama: [`reports/v3`](../../reports/v3/), kode runtime, dan registry. Status audit: 2 Desember 2026.

## Apa yang harus diselamatkan
**P0:** `models/v3/resunet_best_v3.pt` dan checksum, dataset LandCover.ai berpasangan + lisensi, `notebooks/Day49_VegetationCover_V3_Executed.ipynb`, `reports/v3/` termasuk scene split/run_manifest, Git repository commit hash. **P1:** bobot/artefak V4, frontend screenshot, dependency locks, `.env.example`. Jangan backup `.venv/` atau `node_modules/` sebagai source-of-truth; dapat dipasang ulang.

## Strategi 3-2-1 yang belum diverifikasi
Satu working copy di D:, satu backup pada disk fisik lain, satu backup terenkripsi/offsite sesuai izin pemilik data. Lokasi backup kedua dan restore drill saat ini **UNKNOWN**. Dataset mentah dan bobot wajib dicek legalitas sebelum copy ke cloud publik. Jaga file manifest SHA-256 di luar folder backup.

## Perintah non-destruktif Windows
```powershell
$root='D:\porto\100 day\day 49'
$backup='E:\Backups\VegetationCover_Day49'  # ganti dengan drive cadangan nyata
New-Item -ItemType Directory -Force -Path $backup | Out-Null
Copy-Item "$root\models\v3\resunet_best_v3.pt" "$backup\resunet_best_v3.pt" -ErrorAction Stop
Get-FileHash "$backup\resunet_best_v3.pt" -Algorithm SHA256
# Salin data hanya jika izin distribusi dan kapasitas storage mencukupi.
```
Perintah **tidak** dijalankan otomatis; contoh drive E: hanya ilustrasi, jangan anggap backup ada.

## Pemulihan mesin baru
`git clone`, audit commit, pulihkan checkpoint dari backup yang checksum cocok, temukan sumber dataset berizin, install Python/Node, jalankan backend tests + checkpoint smoke, start kedua server, validasi output citra RGB nyata dan catat tanggal/operator serta hasil. Jika file checkpoint gagal hash, **jangan** memuatnya, cari backup sehat. Bila dataset tidak dapat diakses, inference tetap mungkin dengan bobot valid, tetapi retraining tidak dapat direproduksi.

[Kembali ke indeks](README.md) · [English](../en/recovery.md)
