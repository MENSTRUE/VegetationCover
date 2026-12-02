# Day49 Frontend

React 19 + Vite interface with actual FastAPI integration (no fake model outputs). Real data flow: image upload -> POST `/api/predict` -> PNG overlay and segmentation mask -> coverage percentages -> PNG/JSON export. Status indicator uses `/api/health`. Supports upload/drag-drop, validation, loading, failure, empty and responsive states.

## Run (PowerShell)
`cd frontend; npm install; Copy-Item .env.example .env -ErrorAction SilentlyContinue; npm run dev`

Open http://127.0.0.1:5173 after FastAPI is running at port 8000. Build: `npm run build`. No telemetry or uploads to external services are implemented; uploaded images travel to local backend only. API URL configured by `VITE_API_URL`. Browser will have normal CORS constraints. PNG output is a *colorized label map*, not raw indexed classes; the JSON report includes percentage metadata, not the raw label raster.
