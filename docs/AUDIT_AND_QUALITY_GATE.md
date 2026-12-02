# Audit & Quality Gate — Day 49 (2 Desember 2026)

## Batas audit
Sumber: GitHub `MENSTRUE/VegetationCover` branch `main`, tree SHA `aaf65a7b252ee541284649635c26a7f6d9207103`; file kode, konfigurasi, JSON eksperimen, indeks notebook dan visual di tree. Master standar utama dari `MENSTRUE/documentation/prompts/MASTER_PROMPT_DOKUMENTASI.md`. Lampiran master bilingual pengguna juga digunakan. File checkpoint biner dan dataset lokal tidak dapat diperiksa ulang dalam GitHub; hash dan runtime berasal dari log uji pengguna yang tercatat. Kode **tidak diubah** oleh paket dokumentasi.

## Matriks klaim dan bukti
| Klaim | Bukti | Status | Risiko |
|---|---|---|---|
| Pemilihan V3 berdasarkan validation | `reports/v3/validation_model_selection.json`, `models/champion_registry_day49.json` | PASS berbasis artefak | Jangan sebut blind |
| mIoU val 0.709117, exploratory 0.707347 | `reports/v3/heldout_exploratory_metrics.json` | PASS berbasis artefak | Test scene V2 telah dilihat |
| Split 29/6/6; patch 4577/420/420 | `reports/v3/scene_split.json`, `reports/v3/run_manifest.json` | PASS berbasis artefak | Spatial correlation |
| V4 tidak mengungguli V3 | `reports/v4/validation_selection.json` | PASS berbasis artefak | Jangan mengganti hash model utama |
| Source image/mask 41 scenes | `reports/v3/dataset_card.json`, `source_pairs.json` | PASS sebagai laporan penelitian; audit raw terbaru UNKNOWN | Raw data di luar repo |
| Checkpoint SHA-256 `0e517e6e509a14cba0a8fd315e83c235c8d4562a891c3818590b62759748fb83` | registry + log `check_real_checkpoint.py` 4 test PASS | PASS pada Windows pengguna | Tidak tersedia di GitHub, backup kedua UNKNOWN |
| Runtime inference lokal menerima RGB nyata | screenshot `assets/screenshots/Screenshot 2026-12-02 213620.png` + log pengguna | PASS manual satu contoh | Accuracy ground truth UNKNOWN |
| Tombol export PNG/JSON | `frontend/src/pages/App.jsx` | IMPLEMENTED, END-TO-END DOWNLOAD UNKNOWN | Uji tombol belum dicatat |
| Lisensi data/model untuk redistribution | `reports/v3/dataset_card.json` mengharuskan review | UNKNOWN | Jangan publikasikan bobot/data dulu |
| Production deployment | Tidak ada deployment URL, auth, rate limits | NOT IMPLEMENTED | Lokal saja |
| Clean-room reproduction & disaster recovery | Runbook tersedia, backup kedua belum ada bukti | UNKNOWN | Harus drill |

## Mismatch dokumentasi lama
`README.md` lama menyebut `Training NOT STARTED`, `Dataset Gate BLOCKED`, padahal `reports/v3` dan checkpoint pengguna membuktikan training/evaluasi sudah dieksekusi. Dokumen ini menggantinya dengan status yang dibedakan: penelitian V3 selesai dieksekusi, validasi dataset mentah baru tetap dapat diperlukan untuk ulang eksperimen. `docs/DATASET_REGISTRY.md` lama tidak dihapus; catatan historisnya masih berguna, tetapi gate lama tidak dijadikan hasil terakhir. Kelas model tidak identik dengan NDVI atau luas spasial.

## QA paket Markdown
Semua referensi Markdown relatif diuji terhadap gabungan tree repo + file paket; semua asset yang dipanggil sudah ada pada repository. GitHub URLs yang dipakai terverifikasi untuk repository dan file master; URL Kaggle pribadi tidak diklaim bisa diunduh bebas. Link dataset upstream masih perlu review availability dan lisensi distribusi.

## Gate praktis
- **PASS**: research evidence consistency, class order, inference-checksum evidence, original visual paths, backend unit test log.
- **UNKNOWN**: backup kedua, dataset archive checksum, license grant, fresh external/blind test, clean-room restore, end-to-end export QA.
- **NOT READY**: deployment publik.

## Yang tidak dilakukan
Tidak ada training, penyalinan dataset mentah, perubahan source code, upload checkpoint, Git push, pembuktian ulang checksum lokal atau pelaksanaan tes produksi. Markdown ini tidak menggantikan inspeksi ulang laptop pengguna.
