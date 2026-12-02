import base64, hashlib, io, json, math, threading, time
from pathlib import Path
import numpy as np
import torch
from PIL import Image, ImageOps, UnidentifiedImageError
from app.core import config
from app.inference.model import StrongUNet, CLASSES, PALETTE

class ModelUnavailable(RuntimeError):pass
class InputRejected(ValueError):pass

class Predictor:
    def __init__(self):
        self._lock=threading.RLock()
        self.model=None
        self.error='Model not loaded'
        self.sha256=None
        self.tile=384
        self.device='cuda' if torch.cuda.is_available() else 'cpu'

    def load(self):
        with self._lock:
            self.model=None
            self.error=None
            path=config.MODEL_PATH
            try:
                if not path.is_file():raise ModelUnavailable(f'Checkpoint missing: {path}')
                if not config.REGISTRY_PATH.is_file():raise ModelUnavailable('Champion registry missing')
                registry=json.loads(config.REGISTRY_PATH.read_text(encoding='utf-8-sig'))
                expected=registry.get('expected_checkpoint_sha256')
                if not expected:raise ModelUnavailable('Registry SHA256 not specified')
                h=hashlib.sha256()
                with path.open('rb') as f:
                    for chunk in iter(lambda:f.read(4*1024*1024),b''):h.update(chunk)
                self.sha256=h.hexdigest()
                if self.sha256.lower()!=expected.lower():raise ModelUnavailable('Checkpoint SHA256 mismatch')
                # Checkpoint from own vetted research notebook only; never accept uploads as model files.
                state=torch.load(path,map_location='cpu',weights_only=True)
                if state.get('architecture')!='resunet':raise ModelUnavailable('Checkpoint not V3 resunet')
                if state.get('classes')!=CLASSES:raise ModelUnavailable('Checkpoint class order mismatch')
                width=int(state['model_width'])
                tile=int(state.get('tile',384))
                if width<8 or width>128 or tile<64 or tile>1024 or tile%16:raise ModelUnavailable('Unsupported architecture dimensions')
                net=StrongUNet('resunet',width)
                net.load_state_dict(state['state_dict'],strict=True)
                net.to(self.device).eval()
                self.model=net
                self.tile=tile
            except Exception as exc:
                self.error=str(exc)
                self.model=None
        return self.model is not None

    def predict(self,data, filename='image'):
        if self.model is None:raise ModelUnavailable(self.error or 'Model not loaded')
        if len(data)>config.MAX_UPLOAD_BYTES:raise InputRejected('Upload exceeds size limit')
        try:
            with Image.open(io.BytesIO(data)) as im:
                if im.format not in ('PNG','JPEG','WEBP'):raise InputRejected('Only PNG, JPEG or WEBP allowed')
                w,h=im.size
                if w<16 or h<16 or w*h>config.MAX_PIXELS:raise InputRejected('Invalid image dimensions')
                im=ImageOps.exif_transpose(im).convert('RGB')
                rgb=np.asarray(im,dtype=np.uint8)
        except (UnidentifiedImageError,OSError,ValueError) as exc:
            raise InputRejected('Unreadable image') from exc
        h,w=rgb.shape[:2];t=self.tile
        ny=math.ceil(h/t);nx=math.ceil(w/t)
        if ny*nx>config.MAX_TILES:raise InputRejected('Image requires too many tiles')
        mask=np.zeros((h,w),dtype=np.uint8)
        start=time.perf_counter()
        with self._lock, torch.inference_mode():
            for iy in range(ny):
                for ix in range(nx):
                    y=iy*t;x=ix*t
                    crop=rgb[y:min(y+t,h),x:min(x+t,w)]
                    ph,pw=crop.shape[:2]
                    patch=np.pad(crop,((0,t-ph),(0,t-pw),(0,0)),mode='edge')
                    tensor=torch.from_numpy(np.ascontiguousarray(patch.transpose(2,0,1))).unsqueeze(0).float().to(self.device)/255.0
                    logits=self.model(tensor)
                    pred=logits.argmax(1)[0,:ph,:pw].cpu().numpy().astype(np.uint8)
                    mask[y:y+ph,x:x+pw]=pred
        elapsed=round((time.perf_counter()-start)*1000,2)
        palette=np.asarray(PALETTE,dtype=np.uint8)
        color=palette[mask]
        overlay=((rgb.astype(np.uint16)*55+color.astype(np.uint16)*45)//100).astype(np.uint8)
        def png_base64(a):
            b=io.BytesIO();Image.fromarray(a).save(b,format='PNG');return base64.b64encode(b.getvalue()).decode('ascii')
        hist=np.bincount(mask.ravel(),minlength=len(CLASSES))
        return {'filename':filename,'width':w,'height':h,'inference_ms':elapsed,
                'model_sha256':self.sha256,'classes':CLASSES,
                'coverage_percent':{name:round(float(v)*100/mask.size,3) for name,v in zip(CLASSES,hist)},
                'vegetation_percent':round(float(hist[2])*100/mask.size,3),
                'mask_png_base64':png_base64(color),'overlay_png_base64':png_base64(overlay),
                'method':'RGB semantic segmentation; pixel fraction, not NDVI or calibrated area',
                'confidence_calibrated':False,'tile_size':self.tile}

predictor=Predictor()
