"""Run from backend with venv Python, validate real checkpoint loading + basic inference."""
import io, json
import numpy as np
from PIL import Image
from app.services.predictor import predictor
from app.core.config import MODEL_PATH

def main():
    assert predictor.load(),f'FAILED model readiness: {predictor.error}'
    print('[PASS] SHA-256 and state_dict accepted:',MODEL_PATH)
    # Gray synthetic input tests only plumbing, not prediction accuracy.
    image=Image.fromarray(np.full((96,112,3),128,dtype=np.uint8))
    buf=io.BytesIO();image.save(buf,format='PNG')
    out=predictor.predict(buf.getvalue(),'synthetic_smoke_test.png')
    assert out['width']==112 and out['height']==96
    assert abs(sum(out['coverage_percent'].values())-100)<.02
    assert out['vegetation_percent']>=0
    print('[PASS] Inference pipeline for synthetic diagnostic image: no accuracy claim')
    print(json.dumps({k:v for k,v in out.items() if not k.endswith('_base64')},indent=2))

if __name__=='__main__':main()
