# glifos de componentes conexos (letra escura sobre fundo claro)
import numpy as np
from scipy import ndimage as ndi
from PIL import Image
class Src:
    def __init__(s, rgb, bgv, inkv, thr):
        s.g=rgb.mean(2); s.a=np.clip((bgv-s.g)/(bgv-inkv),0,1)
        s.lab,_=ndi.label(s.g<thr); s.objs=ndi.find_objects(s.lab)
    def glyph(s, x0,x1,y0,y1, dil=2):
        keep=np.zeros(s.g.shape,bool)
        for i,sl in enumerate(s.objs,1):
            if sl is None: continue
            ys,xs=np.nonzero(s.lab[sl]==i)
            cx=xs.mean()+sl[1].start; cy=ys.mean()+sl[0].start
            if x0<=cx<x1 and y0<=cy<y1: keep|=s.lab==i
        keep=ndi.binary_dilation(keep,iterations=dil)
        g=s.a*keep
        ys,xs=np.nonzero(g>0.03)
        return g[ys.min():ys.max()+1, xs.min():xs.max()+1].copy()
def scale(g, f, fy=None):
    fy=fy or f
    w=max(1,int(round(g.shape[1]*f))); h=max(1,int(round(g.shape[0]*fy)))
    return np.asarray(Image.fromarray((np.clip(g,0,1)*255).astype(np.uint8)).resize((w,h),Image.LANCZOS)).astype(float)/255
def rot(g, deg):
    im=Image.fromarray((np.clip(g,0,1)*255).astype(np.uint8)).rotate(deg,resample=Image.BICUBIC,expand=True)
    a=np.asarray(im).astype(float)/255; ys,xs=np.nonzero(a>0.03)
    return a[ys.min():ys.max()+1, xs.min():xs.max()+1]
def comb(*parts):
    """parts: (glifo, dx, dy) -> une por máximo"""
    W=max(dx+g.shape[1] for g,dx,dy in parts); H=max(dy+g.shape[0] for g,dx,dy in parts)
    out=np.zeros((H,W))
    for g,dx,dy in parts: out[dy:dy+g.shape[0],dx:dx+g.shape[1]]=np.maximum(out[dy:dy+g.shape[0],dx:dx+g.shape[1]],g)
    return out
def sheet(gs, path, S=4):
    H=max(g.shape[0] for g in gs); W=sum(g.shape[1]+6 for g in gs)
    out=np.full((H,W),255.0); x=0
    for g in gs: out[:g.shape[0],x:x+g.shape[1]]=255-g*255; x+=g.shape[1]+6
    Image.fromarray(out.astype(np.uint8)).resize((W*S,H*S),Image.NEAREST).save(path)
