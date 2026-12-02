# Frontend — React + Vite

## Komponen nyata
Single-page `src/pages/App.jsx` menampilkan sidebar status model, upload via file selection/drag-and-drop, API status, result tabs Overlay/Mask/Original, class composition, export PNG/JSON. Styling `src/styles/main.css`; integrasi `src/services/api.js`, entry `src/main.jsx`. `VITE_API_URL` dari `.env.example` atau default `http://127.0.0.1:8000`. Tidak ada database, login, routing multi-page atau caching hasil di server.

## Build dan menjalankan
```powershell
cd frontend
npm ci
npm run build
npm run dev
```
UI di `http://127.0.0.1:5173`; backend harus hidup di port 8000 dan melewati pemeriksaan checkpoint. Tidak ada upload otomatis ke pihak ketiga menurut kode yang diaudit. Browser real-image inference terlihat berhasil pada screenshot; tes export tiap tombol di lingkungan bersih belum dilaporkan. UX error/loading wajib dicek bila backend offline atau file invalid.

## Kontrak dan keamanan
Frontend mengirim `FormData` dengan field `file` ke `POST /api/predict`, menerima JSON/base64 mask/overlay. Kunci atau token jangan disimpan pada `VITE_` variables (terlihat oleh browser). Baca [API Contract](../docs/id/architecture.md), [Deployment](../docs/id/deployment.md), [Troubleshooting](../docs/id/troubleshooting.md).
