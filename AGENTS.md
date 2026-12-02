# AGENTS — Day 49 VegetationCover

## Mandat dan source of truth
Repository riset segmentasi 5 kelas, bukan aplikasi NDVI atau penghitung luasan GIS. Prioritas sumber: (1) kode runtime (`backend/app`, `frontend/src`), (2) hasil `reports/v3` dan `reports/v4` yang dieksekusi, (3) model registry + hash, (4) notebook dan split manifest, (5) README dan docs. Jika bentrok, catat mismatch dan jangan buat klaim baru.

## Struktur tetap & sebelum mengubah
Pertahankan root `assets/ backend/ docs/ frontend/ models/ notebooks/ reports/ scripts/` beserta README, AGENTS, LICENSE, `.gitignore`, `.env.example`. Jangan tambah `datasets/` atau ubah urutan kelas. Baca `git status`, README relevan, `reports/v3/run_manifest.json`, `models/champion_registry_day49.json`, dan dataset registry sebelum perubahan. Buat diff minimal, jangan timpa file tanpa backup/diff, jangan retrain hanya untuk mengisi artefak.

## Integritas model
Champion `StrongUNet('resunet',width=32)`, urutan kelas `background/building/woodland/water/road`, input RGB [0,1] NCHW, inferensi tile 384. Hash champion `0e517e6e509a14cba0a8fd315e83c235c8d4562a891c3818590b62759748fb83`. Jangan ganti bobot, nama kelas, color mapping, threshold argmax atau hasil metrik tanpa tes dan catatan lineage. Model dan raw dataset tidak boleh dipublikasikan tanpa kajian lisensi. Checkpoint eksternal harus berasal dari sumber tepercaya, bukan file upload API.

## Aturan penelitian
Lindungi split scene 29/6/6 seed 42. Scene test V2 sudah pernah dilihat: V3 test berstatus *exploratory reused-scene*, BUKAN blind test. Val mIoU 0.709117 memilih V3; V4 memilih V3 epoch 0. Jangan mengklaim 80% mIoU, accuracy regional, NDVI, confidence calibration, ataupun production readiness. Klaim kuantitatif perlu file JSON/CSV sumber.

## Backend, frontend, keamanan
Backend: validasi bytes, MIME, decoded format, pixel/tile caps; FastAPI status harus jujur dan error 4xx/503 tepat; gunakan model terverifikasi, jangan output palsu. Frontend: real API via `VITE_API_URL`, loading/error/empty state; export sesuai response nyata; tidak ada fake preview. Jangan menyimpan raw images kecuali fitur retention ditambahkan dengan izin. Jangan expose server lokal secara publik tanpa auth, batas permintaan dan review keamanan.

## Dokumentasi
Pertahankan ID/EN setara dalam `docs/id` dan `docs/en`; setiap gambar markdown harus path relatif yang ada. Perbarui component READMEs dan QA matrix jika perubahan API, preprocessing, model, split, atau UI. Jangan klaim pengujian berhasil tanpa log.

## Definition of Done & Git
1) `git status` direview. 2) `python -m pytest -q` dan real checkpoint smoke test bila model ada. 3) `npm ci && npm run build`. 4) Screenshot end-to-end hanya dari app nyata. 5) `git diff --check`, cek secrets/ukuran, commit profesional, push hanya setelah review. Jangan lakukan force push atau hapus bukti eksperimen.
