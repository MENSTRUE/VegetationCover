# Troubleshooting dan QA

> Day 49 VegetationCover · sumber utama: [`reports/v3`](../../reports/v3/), kode runtime, dan registry. Status audit: 2 Desember 2026.

## Masalah umum
| Gejala | Dugaan penyebab | Periksa / perbaikan |
|---|---|---|
| `model_unavailable` | Bobot tidak ada, hash salah, kelas salah | `Get-FileHash models/v3/resunet_best_v3.pt -Algorithm SHA256`; bandingkan registry; jalankan `backend/check_real_checkpoint.py` |
| `503` API | Model belum load | GET `/api/health`; baca error dan cek file lokal |
| Frontend tidak bisa hubungi API | Uvicorn mati atau `VITE_API_URL` keliru | Buka `http://127.0.0.1:8000/api/health`; cek `.env` frontend tanpa secret |
| `413`/`422`/`415` | File terlalu besar, corrupt, atau MIME tak didukung | Gunakan RGB PNG/JPG/WEBP di bawah 12 MiB; ukuran decoded ≤ 16M pixel |
| Install pip terhenti | Unduhan dibatalkan / dependency | Aktifkan `.venv`, ulang `pip install -r requirements.txt`, `pip check`; tidak perlu hapus venv |
| Plot/visual rusak di GitHub | Relative path berbeda | Jalankan `scripts/Day49_Docs_Install.ps1` audit yang tersedia di paket dokumentasi; cek tautan |
| Percentage berbeda dari luas GIS | Metric adalah fraksi pixel | Jangan ubah menjadi hektare tanpa ground sample distance/CRS valid |

## QA minimum
`python -m pytest -q` (4 tests PASS pada log sebelumnya), `python check_real_checkpoint.py` (checksum+synthetic diagnostic PASS), `npm ci`, `npm run build`, uji image RGB nyata; cek download mask/overlay/JSON secara manual. Uji browser otomatis dan verifikasi deployment belum tersedia.

[Kembali ke indeks](README.md) · [English](../en/troubleshooting.md)
