import numpy as np
from scipy import ndimage as ndi
def extract(alpha, a, b, thr=0.35):
    lab,n=ndi.label(alpha>thr)
    keep=np.zeros(alpha.shape,bool)
    for i,sl in enumerate(ndi.find_objects(lab),1):
        ys,xs=np.nonzero(lab[sl]==i); cx=xs.mean()+sl[1].start
        if a<=cx<b: keep|=lab==i
    keep=ndi.binary_dilation(keep,iterations=1)
    g=alpha*keep
    cols=np.nonzero(g.max(0)>0.05)[0]
    return g[:,cols[0]:cols[-1]+1]
def layout(glyphs, gap=3, start=0, W=None):
    """glyphs: lista de arrays ou números (espaço em px)"""
    H=next(g for g in glyphs if not np.isscalar(g)).shape[0]
    tot=start+sum((g if np.isscalar(g) else g.shape[1]+gap) for g in glyphs)
    out=np.zeros((H,max(W or 0,int(tot)+2))); x=start
    for g in glyphs:
        if np.isscalar(g): x+=g; continue
        out[:,x:x+g.shape[1]]=np.maximum(out[:,x:x+g.shape[1]],g); x+=g.shape[1]+gap
    return out, x
def squeeze(g, f):
    from PIL import Image
    w=max(1,int(round(g.shape[1]*f)))
    return np.asarray(Image.fromarray((g*255).astype(np.uint8)).resize((w,g.shape[0]),Image.LANCZOS)).astype(float)/255
def fit(glyphs, gap, start, umax):
    """acha o fator de largura para caber até umax"""
    for f in np.arange(1.0,0.6,-0.01):
        gs=[g if np.isscalar(g) else squeeze(g,f) for g in glyphs]
        out,e=layout([g if not np.isscalar(g) else int(round(g*f)) for g in gs],gap,start)
        if e<=umax: return gs,f
    return gs,f
