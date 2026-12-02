from fastapi.testclient import TestClient
from app.main import app
from app.services.predictor import predictor

def test_unavailable_is_explicit():
    old=predictor.model
    try:
        predictor.model=None
        with TestClient(app) as client:
            predictor.model=None
            r=client.post('/api/predict',files={'file':('x.png',b'bad image','image/png')})
            assert r.status_code==503
    finally:
        predictor.model=old

def test_health_schema():
    with TestClient(app) as client:
        assert 'model_loaded' in client.get('/api/health').json()

def test_invalid_media():
    with TestClient(app) as client:
        r=client.post('/api/predict',files={'file':('foo.txt',b'123','text/plain')})
        assert r.status_code==415
