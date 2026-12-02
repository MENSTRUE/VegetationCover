"""Architecture copied from the executed Day49 V3 notebook, not a pretrained substitute."""
import torch
from torch import nn

CLASSES = ['background','building','woodland','water','road']
PALETTE = [[0,0,0],[230,75,65],[43,152,83],[54,140,237],[253,196,66]]

class ConvBlock(nn.Module):
    def __init__(self,cin,cout,residual=True):
        super().__init__()
        self.residual=residual
        self.net=nn.Sequential(nn.Conv2d(cin,cout,3,padding=1,bias=False),nn.BatchNorm2d(cout),nn.SiLU(),
            nn.Conv2d(cout,cout,3,padding=1,bias=False),nn.BatchNorm2d(cout))
        self.skip=nn.Identity() if cin==cout else nn.Conv2d(cin,cout,1,bias=False)
        self.act=nn.SiLU()
    def forward(self,x):return self.act(self.net(x)+self.skip(x)) if self.residual else self.act(self.net(x))

class ASPP(nn.Module):
    def __init__(self,channels):
        super().__init__()
        self.paths=nn.ModuleList([nn.Sequential(nn.Conv2d(channels,channels//2,3,padding=d,dilation=d,bias=False),
            nn.BatchNorm2d(channels//2),nn.SiLU()) for d in (1,2,4)])
        self.project=nn.Sequential(nn.Conv2d(channels//2*3,channels,1,bias=False),nn.BatchNorm2d(channels),nn.SiLU())
    def forward(self,x):return self.project(torch.cat([f(x) for f in self.paths],dim=1))

class StrongUNet(nn.Module):
    def __init__(self,variant='resunet',width=32):
        super().__init__()
        if variant not in ('resunet','aspp_unet'):raise ValueError('Unknown variant')
        self.variant=variant
        self.a=ConvBlock(3,width);self.b=ConvBlock(width,width*2)
        self.c=ConvBlock(width*2,width*4);self.d=ConvBlock(width*4,width*8)
        self.bridge=ConvBlock(width*8,width*12)
        self.context=ASPP(width*12) if variant=='aspp_unet' else nn.Identity()
        self.upd=ConvBlock(width*12+width*8,width*8)
        self.upc=ConvBlock(width*8+width*4,width*4)
        self.upb=ConvBlock(width*4+width*2,width*2)
        self.upa=ConvBlock(width*2+width,width)
        self.pool=nn.MaxPool2d(2)
        self.out=nn.Conv2d(width,len(CLASSES),1)
    def forward(self,x):
        a=self.a(x);b=self.b(self.pool(a));c=self.c(self.pool(b));d=self.d(self.pool(c))
        z=self.context(self.bridge(self.pool(d)))
        def combine(z,skip,block):
            z=nn.functional.interpolate(z,size=skip.shape[-2:],mode='bilinear',align_corners=False)
            return block(torch.cat((z,skip),dim=1))
        z=combine(z,d,self.upd);z=combine(z,c,self.upc);z=combine(z,b,self.upb);z=combine(z,a,self.upa)
        return self.out(z)
