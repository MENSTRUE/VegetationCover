# Dataset card & provenance

> Day 49 VegetationCover · sumber utama: [`reports/v3`](../../reports/v3/), kode runtime, dan registry. Status audit: 2 Desember 2026.

## Identitas dan pemanfaatan
LandCover.ai v1, penyedia proyek LandCover.ai; sumber resmi https://landcover.ai/ dan paper Boguszewski dkk. CVPRW 2021. Riset V3 memakai 41 orthophoto RGB dan mask semantic segmentation, bukan semua scene yang mungkin ada pada sumber. Input Kaggle: `/kaggle/input/datasets/wafabila/vegetationcover-dataset/sources/landcover.ai.v1`. Arsip lokal yang pernah tercatat: `D:\porto\100 day\Environment_Datasets\Day49_Vegetation_Cover\landcover.ai.v1.zip`; keberadaan/CRC arsip terbaru belum diaudit dari mesin ini.

## Label dan split
0 background, 1 building, 2 woodland, 3 water, 4 road. Source-pair evidence: `reports/v3/source_pairs.json`. 29/6/6 scene split seed 42; 4.577/420/420 sampled patch (manifest). Unit split scene, unit training patch 384×384. Sampling training kelas langka (IDs 1,3,4) tidak boleh bocor ke val/test. Lokasi hasil audit `reports/v3/input_inventory.json`, `source_scene_stats.json`, `tile_index.json`, `scene_split.json`.

## Lisensi, pemeriksaan integritas dan recovery
Status izin redistribusi citra LandCover.ai dari **distribusi yang dipakai**: **BELUM TERVERIFIKASI**; cek persyaratan upstream dan pemilik dataset Kaggle sebelum mirroring. Tanggal akses asli dan SHA-256 keseluruhan arsip tidak tercatat di registry publik; catat kemudian dari log/arsip. Kandidat dataset tree-canopy lokal lain tidak digunakan sebagai ground truth V3 tanpa bukti. Pulihkan dari (1) arsip lokal, (2) backup pribadi terverifikasi, (3) salinan Kaggle milik pengguna, (4) sumber resmi setelah audit lisensi; selalu bandingkan daftar scene-mask dan hash. File backup kedua belum tercatat.

## Risiko dan batas
Scene wilayah Polandia; spatial adjacency mungkin berkorelasi, duplikasi antar scene dan domain shift harus diuji sebelum klaim generalisasi. Split V2 scene test pernah dievaluasi sehingga test V3 bukan blind. Dataset card ini tidak menyiratkan dataset telah diaudit ulang secara langsung dalam sesi dokumentasi ini.

[Kembali ke indeks](README.md) · [English](../en/dataset_provenance.md)
