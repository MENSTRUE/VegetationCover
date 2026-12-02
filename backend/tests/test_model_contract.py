import torch
from app.inference.model import StrongUNet,CLASSES

def test_v3_output_shape_and_order():
    assert CLASSES == ['background','building','woodland','water','road']
    net=StrongUNet('resunet',16).eval()
    with torch.inference_mode():
        pred=net(torch.zeros(1,3,64,64))
    assert pred.shape==(1,5,64,64)
