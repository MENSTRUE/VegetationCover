from contextlib import asynccontextmanager
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.services.predictor import predictor,ModelUnavailable,InputRejected
from app.core.config import ALLOWED_ORIGINS,MAX_UPLOAD_BYTES
from app.inference.model import CLASSES,PALETTE

@asynccontextmanager
async def lifespan(app:FastAPI):
    predictor.load()
    yield

app=FastAPI(title='VegetationCover Day49 API',version='0.1.0',lifespan=lifespan)
app.add_middleware(CORSMiddleware,allow_origins=ALLOWED_ORIGINS,allow_credentials=False,
                   allow_methods=['GET','POST'],allow_headers=['Content-Type'])

@app.get('/api/health')
def health():
    return {'status':'ready' if predictor.model is not None else 'model_unavailable',
            'model_loaded':predictor.model is not None,'error':predictor.error,'device':predictor.device}

@app.get('/api/model')
def model_info():
    return {'loaded':predictor.model is not None,'classes':CLASSES,'palette':PALETTE,
            'checkpoint_sha256':predictor.sha256,'architecture':'V3 Residual U-Net',
            'tile_size':predictor.tile,'metric_claims':'Not re-evaluated by API'}

@app.post('/api/predict')
async def predict(file:UploadFile=File(...)):
    if file.content_type not in ('image/png','image/jpeg','image/webp'):
        raise HTTPException(415,'Upload PNG, JPEG or WEBP')
    data=await file.read(MAX_UPLOAD_BYTES+1)
    if len(data)>MAX_UPLOAD_BYTES:raise HTTPException(413,'File too large')
    try:
        return predictor.predict(data,file.filename or 'image')
    except ModelUnavailable as e:raise HTTPException(503,str(e)) from e
    except InputRejected as e:raise HTTPException(422,str(e)) from e
