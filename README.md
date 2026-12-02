# VegetationCover — Day 49 / 100 Days of Projects

**Status:** prototipe riset dengan inferensi lokal berjalan; **belum** deployment publik atau validasi lintas wilayah. Bahasa utama: Indonesia. [English documentation](docs/en/README.md).

## Ringkasan eksekutif, masalah, dan kegunaan
VegetationCover melakukan **semantic segmentation RGB per piksel** terhadap citra udara menjadi lima kelas: `background`, `building`, `woodland`, `water`, `road`. Hasilnya adalah mask warna, overlay, komposisi piksel, dan persentase `woodland` pada gambar yang dikirim. Pengguna sasaran adalah peneliti citra udara, pengembang GIS dan mahasiswa yang memerlukan prototipe visual berbasis model nyata. Pertanyaan riset: sebaik apa Residual U-Net dibanding ASPP U-Net pada split scene LandCover.ai v1, dan sejauh mana inference lokal bekerja pada citra baru?

**Bukan** pengukur NDVI, tutupan kanopi definitif, luas hektare, sistem GIS terkalibrasi, diagnosis deforestasi, atau pemetaan Indonesia yang telah divalidasi. Persentase `woodland` berasal dari jumlah piksel prediksi, bukan verifikasi lapangan. Jangan pakai hasil sebagai dasar keputusan keselamatan atau regulasi tanpa verifikasi tambahan.

## Before — Now — Next
| Fase | Bukti/keadaan |
|---|---|
| Before | Dataset LandCover.ai v1 dan V2 pernah dieksplorasi; scene test V2 sudah dilihat sehingga tidak menjadi blind test baru. |
| Now | V3 Residual U-Net terpilih berdasarkan validation mIoU; V4 road-aware tidak meningkat; FastAPI + React berjalan lokal dan memproses satu contoh citra RGB nyata; 4 backend tests PASS di lingkungan pengguna. |
| Next | Periksa recovery di mesin bersih, lisensi redistribusi data/model, backup kedua, validasi citra dan mask independen, build browser & ekspor tombol secara otomatis, deployment hardening. |

## Fitur dan tingkat kematangan
| Fitur | Status | Bukti / batas |
|---|---|---|
| Model V3 dengan pemeriksaan checksum dan class order | Terverifikasi pada Windows pengguna | `backend/check_real_checkpoint.py` dan log pengguna; tidak berarti prediksi selalu benar |
| Upload PNG/JPEG/WEBP dan inferensi FastAPI | Terimplementasi; satu end-to-end nyata terlihat | `backend/app/main.py`, `backend/app/services/predictor.py`, screenshot UI |
| Overlay, colored mask, komposisi piksel, tombol export | Terimplementasi | `frontend/src/pages/App.jsx`; hasil unduhan setiap tombol belum diaudit end-to-end |
| Akurasi citra eksternal/Indonesia | Belum dievaluasi | Tidak ada mask ground truth eksternal |
| Auth, penyimpanan pengguna, cloud deployment | Tidak diimplementasikan | Tidak boleh diklaim production-ready |

## Arsitektur dan alur
```mermaid
flowchart LR
 A[RGB PNG/JPEG/WEBP] --> B[React/Vite :5173]
 B -->|multipart/form-data| C[FastAPI :8000]
 C --> D[Validasi ukuran, format, piksel]
 D --> E[Tile 384 px, RGB float32 / 255]
 E --> F[V3 StrongUNet ResUNet, 5 logits]
 F --> G[Argmax mask, overlay, frekuensi piksel]
 G -->|JSON + PNG base64| B
 H[models/champion_registry_day49.json] --> I[SHA-256 + state_dict gate]
 J[models/v3/resunet_best_v3.pt lokal] --> I
 I --> F
```
Server **tidak** melakukan training. Predict API menolak checkpoint hilang atau checksum berbeda; API hanya dibuka lokal dalam contoh setup. Tidak ada database.

## Data dan label
Sumber utama adalah [LandCover.ai](https://landcover.ai/) v1 (Boguszewski dkk., CVPR Workshops 2021); penelitian memproses **41 scene berpasangan RGB/mask** dari `/kaggle/input/datasets/wafabila/vegetationcover-dataset/sources/landcover.ai.v1`. Salinan lokal historis dicatat di `docs/DATASET_REGISTRY.md` dan `docs/DATASET_PATHS.txt`. Urutan kelas tetap: `0 background`, `1 building`, `2 woodland`, `3 water`, `4 road`. Lisensi distribusi spesifik dan izin rehosting citra perlu diverifikasi: **jangan redistribusikan data mentah** sebelum jelas. [Dataset card](docs/id/dataset_provenance.md).

Audit bersandar pada `reports/v3/input_inventory.json`, `source_pairs.json`, `scene_split.json`, `tile_index.json`, dan kelas pada `reports/v3/dataset_card.json`. Split menggunakan **scene** (bukan patch acak) seed 42: **29 train / 6 validation / 6 test**; manifest mencatat 4.577 train, 420 validation, 420 test patch. Tile 384×384; sampling kelas langka hanya untuk training. Risiko kemiripan spasial dan eksposur hasil V2 tetap ada; status deduplikasi image-hash global dan audit geografis independen **belum terbukti**. Lihat [metodologi](docs/id/methodology.md) dan [keterbatasan](docs/id/limitations.md).

## Eksperimen, champion, dan evaluasi
V3 membandingkan `StrongUNet(resunet, width=32)` dengan `StrongUNet(aspp_unet, width=32)`; pemilihan berdasarkan **validation mean IoU**, bukan test. Konfigurasi tercatat: seed 42, maksimal 45 epoch, patience 9, batch 6, LR 3e-4, weight decay 2e-4, loss 0,65 weighted CE + 0,35 Dice. [Konfigurasi asli](reports/v3/config.json), [selection JSON](reports/v3/validation_model_selection.json).

| Eksperimen | Validation mIoU | Keputusan |
|---|---:|---|
| V3 Residual U-Net | **0,709117** | Champion |
| V3 ASPP U-Net | 0,672193 | Baseline pembanding |
| V4 road-aware fine-tune | 0,709117 (checkpoint V3 epoch 0) | Tidak ada improvement; V3 dipertahankan |

Champion V3: validation mDice **0,823523**, pixel accuracy **0,908093**; reused-scene exploratory test mIoU **0,707347**, mDice **0,821607**, pixel accuracy **0,914814** (420 patch). Ini **bukan blind independent test** karena scene V2 pernah diperiksa. Per-class IoU dan confusion matrix ada di [evaluation](docs/id/evaluation.md) dan JSON asli `reports/v3/model_card.json`. Tidak ada klaim 80% mIoU atau generalisasi wilayah Indonesia.

### Visual penelitian asli
![Training curves](reports/v3/unclassified/plots/training_curves.png)
*Kurva eksperimen V3 dari artefak penelitian; bukan hasil yang disimulasikan.*

![Per class IoU](reports/v3/unclassified/plots/per_class_iou.png)
*Perbedaan performa kelas, terutama kelemahan segmentasi jalan.*

![Confusion matrix](reports/v3/unclassified/plots/heldout_confusion.png)
*Confusion matrix pada exploratory reused-scene test, bukan blind test.*

![Ground truth versus prediction](reports/v3/unclassified/plots/true_vs_pred.png)
*Contoh prediksi asli pada subset riset.*

![Application screenshot](assets/screenshots/Screenshot%202026-12-02%20213620.png)
*Frontend lokal yang sudah terhubung inference V3; screenshot tidak membuktikan keakuratan pixel-level.*

## Artefak, checkpoint, dan kontrak inferensi
Checkpoint utama **`models/v3/resunet_best_v3.pt`** berukuran **26.450.681 byte** dalam V3 run manifest; di GitHub publik tidak terdapat bobot `.pt` (diabaikan oleh `.gitignore`). SHA-256 yang telah diuji pada laptop pengguna:

`0e517e6e509a14cba0a8fd315e83c235c8d4562a891c3818590b62759748fb83`

Checkpoint dimuat via `torch.load(...,weights_only=True)` dengan `architecture=resunet`, `model_width=32`, `classes` sesuai urutan di atas dan strict `load_state_dict`. Masukan: RGB → EXIF transpose → `float32` NCHW/255; inference bertile 384, padding tepi, tanpa overlap / blending. Output: 5-channel logits → argmax, colored mask dan overlay; per kelas adalah persentase **piksel**, confidence tidak dikalibrasi. Pembahasan lengkap: [model card](docs/id/model_card.md).

**Cara memperoleh bobot:** cek salinan lokal dan backup pribadi dahulu. Referensi checkpoint penelitian ada di Kaggle input `/kaggle/input/datasets/wafabila/v3-vegetation-cover/models/resunet_best_v3.pt`, yang mungkin memerlukan akses pemilik. **Belum ada URL publik terverifikasi untuk mengunduh checkpoint**. Jangan mengarang GitHub Releases atau men-training ulang bila file benar masih tersedia.

## Instalasi dan menjalankan — Windows PowerShell
Persyaratan: Git, Python 3.11 yang kompatibel dengan requirements backend, Node.js + npm. Contoh lokal berbasis CPU atau CUDA yang dikenali PyTorch, tanpa janji FPS. Clone dan salin checkpoint tepercaya (di luar Git) sebelum menjalankan tes.

```powershell
 git clone https://github.com/MENSTRUE/VegetationCover.git
 cd VegetationCover
 # Salin bobot terverifikasi dari backup ke models/v3/resunet_best_v3.pt
 Get-FileHash .\models\v3\resunet_best_v3.pt -Algorithm SHA256
 cd backend
 py -3.11 -m venv .venv
 .\.venv\Scripts\python.exe -m pip install -r requirements.txt
 .\.venv\Scripts\python.exe -m pip check
 .\.venv\Scripts\python.exe -m pytest -q
 .\.venv\Scripts\python.exe check_real_checkpoint.py
 .\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```
Di terminal kedua:
```powershell
 cd VegetationCover\frontend
 npm ci
 npm run build
 npm run dev
```
Buka `http://127.0.0.1:5173`; API dokumentasi `http://127.0.0.1:8000/docs`. `frontend/.env.example` menyediakan `VITE_API_URL`. Pastikan port 8000 dan 5173 belum dipakai service lain.

## API dan pengujian
- `GET /api/health`: `status`, `model_loaded`, `error`, `device`.
- `GET /api/model`: class order, palette, checksum, tile_size, status load.
- `POST /api/predict`: form field **`file`**; PNG/JPEG/WEBP; mengembalikan dimensi, latency, model_sha256, `coverage_percent`, `vegetation_percent`, `mask_png_base64`, `overlay_png_base64`.
- Default: 12 MiB upload, 16 juta pixel, maksimal 400 tiles. 413 terlalu besar, 415 tipe tak didukung, 422 gambar invalid, 503 checkpoint unavailable. Pengujian API lokal 4 PASS dari log pengguna; uji ekspor file secara otomatis belum dilaporkan. [Panduan API](docs/id/architecture.md).

## Reproducibility, backup, deployment dan keamanan
Jalur inference **tanpa retraining** adalah prioritas. Cek SHA-256 setiap kali memulihkan checkpoint. Jalur retraining: akses 41 scene dan mask asli, baca manifest/seed di `reports/v3`, eksekusi `notebooks/Day49_VegetationCover_V3_Executed.ipynb` di Kaggle dengan versi dependency yang sesuai. Notebook V4 adalah percobaan fine-tune non-champion. Eksekusi clean-room pada mesin baru **belum diverifikasi**. [Reproducibility](docs/id/reproducibility.md) · [Backup & recovery](docs/id/recovery.md).

Prototipe memakai CORS terbatas pada loopback; tanpa autentikasi, rate limiting, audit logging, retensi, scanning konten lanjutan, dan standar keamanan layanan publik. Jangan mengekspose Uvicorn langsung ke Internet. Dataset dan checkpoint dapat memiliki batas lisensi tersendiri dari kode; periksa `LICENSE`. [Deployment](docs/id/deployment.md), [Troubleshooting](docs/id/troubleshooting.md).

## Roadmap terukur
1. **P0:** simpan checkpoint dan dataset pada backup kedua, verifikasi checksum kedua lokasi; isi sumber unduh yang benar di registri.
2. **P0:** jalankan tes export mask/overlay/report dan inference image+GT pada set independen yang tidak pernah dilihat.
3. **P1:** dokumentasikan kontrol near-duplicate/spatial overlap dan eksperimen non-Polandia.
4. **P1:** jalankan build frontend / test API pada mesin bersih dengan versi dependency terkunci.
5. **P2:** hardening production (auth, quotas, security monitoring) bila deployment publik diperlukan.

## FAQ
**Apakah 22,68% itu akurasi?** Tidak, hanya fraksi woodland pixel dari screenshot contoh.

**Apakah checkpoint ada di GitHub?** Tidak pada tree yang diaudit; diperlukan backup lokal.

**Harus training ulang?** Tidak bila checkpoint terverifikasi tersedia.

**Apakah evaluation test independen?** Tidak; scene test sebelumnya telah dilihat pada V2.

**Apakah foto ponsel cocok?** Input ideal orthophoto RGB top-down; foto di luar domain dapat menghasilkan prediksi tak andal.

## Dokumentasi dan referensi
[Daftar dokumentasi ID/EN](docs/README.md) · [Audit bukti dan QA](docs/AUDIT_AND_QUALITY_GATE.md) · [Model card](docs/id/model_card.md) · [Dataset card](docs/id/dataset_provenance.md) · [Disaster recovery](docs/id/recovery.md) · [Scripts](scripts/README.md).

Referensi primer: [LandCover.ai](https://landcover.ai/); Boguszewski dkk., *LandCover.ai: Dataset for Automatic Mapping of Buildings, Woodlands, Water and Roads from Aerial Imagery* (CVPRW 2021); artefak eksperimen internal dan README dari repository ini. Hak cipta dan lisensi data/model harus dikaji terpisah dari lisensi kode.
