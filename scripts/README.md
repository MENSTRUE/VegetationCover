# Scripts and Documentation Installer

Folder `scripts/` proyek saat diaudit hanya berisi `.gitkeep`. Paket dokumentasi yang diunduh menyertakan `Day49_Docs_Install.ps1` **di luar struktur proyek sebelum diinstal**. Skrip mengimpor `.md` ke path tepat, membuat backup file yang berbeda terlebih dulu, memeriksa path aman, menolak perubahan kode/bobot, mengeluarkan ringkasan dan tidak melakukan commit atau push otomatis.

Jalankan dari direktori hasil ekstraksi paket: `& .\Day49_Docs_Install.ps1 -ProjectRoot 'D:\porto\100 day\day 49'`. Mode `-WhatIf` memperlihatkan rencana. Setelah import, cek `git status`, `git diff --check`, `git diff -- README.md AGENTS.md docs models notebooks reports assets backend frontend scripts`, lalu commit manual. Tidak perlu menghapus `.gitkeep`. Lihat `README_PACKAGE.md` di ZIP dan [Recovery](../docs/id/recovery.md).
