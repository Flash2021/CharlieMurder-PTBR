import sys; sys.path.insert(0,'scripts/fim')
import numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi
from hand import *
rgb=np.asarray(Image.open('analise/fim/p13.png').convert('RGB')).astype(float)
src=Src(rgb,225,25,110)
def gv(a,b): return src.glyph(a,b,30,95)
def gr(a,b): return src.glyph(a,b,95,170)
def gs(a,b): return src.glyph(a,b,170,245)
def gg(a,b): return src.glyph(a,b,245,300)
V=gv(322,343); I_v=gv(346,368); L_v=gv(370,392); A_v=gv(413,433); N_v=gv(452,474)
R_r=gr(297,318); E_r=gr(314,336); I_r=gr(378,394); L_r=gr(394,407); T_r=gr(450,468); O_r=gr(484,501)
hab=src.glyph(336,379,95,170)            # HAB junto: B = colunas a partir de x=364
B_r=hab[:, 364-336:]; B_r=B_r[:, np.nonzero(B_r.max(0)>0.05)[0][0]:]
S=gs(308,344); U_s=gs(349,371); P_s=gs(378,397); O_s=gs(429,451); R_s=gs(457,478)
G=gg(350,381); R_g=gg(384,406); O_g=gg(407,424); U_g=gg(427,444); P_g=gg(449,468)
# --- letras montadas ---
# D = haste do P + metade direita do O
c=int(np.argmax(I_r.sum(0))); stem=I_r[8:-8, max(0,c-4):c+4]
oh=O_s[:, O_s.shape[1]//2-1:]; stem=scale(stem,1.0,(O_s.shape[0]-2)/stem.shape[0])
D=comb((stem,0,1),(oh,3,0))
C=G.copy(); C[18:35,12:]=0
C=C[:, :np.nonzero(C.max(0)>0.05)[0][-1]+1]
# acentos feitos de traços do próprio letreiro
_o=O_g; _h=_o.shape[0]; _w=_o.shape[1]
arco1=_o[:int(_h*0.28), :int(_w*0.62)]            # metade esquerda do arco de cima (sobe e desce)
arco2=_o[int(_h*0.72):, int(_w*0.38):]            # metade direita do arco de baixo (desce e sobe)
til=comb((arco1,0,0),(arco2,arco1.shape[1]-3,arco1.shape[0]-int(arco2.shape[0]*0.55)))
til=scale(til,17/til.shape[1],8/til.shape[0]); til=np.clip(ndi.grey_dilation(til,size=(2,2))*1.2,0,1)
c=int(np.argmax(I_r.sum(0))); traco=I_r[8:-8, max(0,c-4):c+4]
crase=rot(scale(traco,1.0,13/traco.shape[0]),35)
ced=S[S.shape[0]//2+4:, :S.shape[1]//2+4]; ced=scale(ced,9/ced.shape[1],8/ced.shape[0]); ced=np.clip(ndi.grey_dilation(ced,size=(3,2))*1.2,0,1)
def acento(base, ac, dy=-3, dx=0):
    """ac em cima (dy<0 = folga) ou embaixo se dy=='baixo'"""
    w=max(base.shape[1],ac.shape[1])
    if dy=='baixo':
        return comb((base,0,0),(ac,(base.shape[1]-ac.shape[1])//2+dx,base.shape[0]-5)), 0
    h=ac.shape[0]-dy
    return comb((ac,(base.shape[1]-ac.shape[1])//2+dx,0),(base,0,h)), h
HS={'v':44,'r':52,'s':52,'g':40}
# (glifo, linha de origem, extra acima da linha de base)
def L(*items): return list(items)
lines=[
 # texto, altura-alvo, x inicial, base em x0, inclinação
 (L((G,'g'),(R_g,'g'),(U_g,'g'),(P_g,'g'),(O_g,'g'),14,(D,'s'),(E_r,'r')), 44, 318, 86, -0.075),
 (L((A_v,'v'),(P_s,'s'),(O_s,'s'),(I_v,'v'),(O_g,'g'),14,('À','v')), 50, 304, 164, -0.075),
 (L((R_r,'r'),(E_r,'r'),(A_v,'v'),(B_r,'r'),(I_r,'r'),(L_r,'r'),(I_v,'v'),(T_r,'r'),(A_v,'v'),('Ç','g'),('Ã','v'),(O_r,'r')), 47, 302, 236, -0.06),
 (L((D,'s'),(E_r,'r'),14,(V,'v'),(I_v,'v'),(L_v,'v'),('Õ','g'),(E_r,'r'),(S,'s')), 42, 322, 292, -0.04),
]
H0,W0=rgb.shape[:2]
alpha=np.zeros((H0,W0))
rng=np.random.default_rng(7)
def montar(items,ht,x,base0,sl,fx,alpha,draw):
    xs=x
    rng=np.random.default_rng(7)
    for it in items:
        if np.isscalar(it): x+=int(it*ht/44*fx); continue
        g,ln=it; up=0
        f=ht/HS[ln]
        if isinstance(g,str):
            if g=='À': g2,up=acento(scale(A_v,f),crase,-2,-2)
            if g=='Ã': g2,up=acento(scale(A_v,f),til,-2)
            if g=='Õ': g2,up=acento(scale(O_g,f),til,-2)
            if g=='Ç': g2,up=acento(scale(C,f),ced,'baixo'); g2=g2
            gg_=g2
        else:
            gg_=scale(g,f*rng.uniform(0.95,1.05),f)
        if fx<1 and not isinstance(g,str): gg_=scale(gg_,fx,1.0)
        h=gg_.shape[0]; base=base0+sl*(x-xs)
        bot=h if not (isinstance(g,str) and g=='Ç') else h-ced.shape[0]+3
        y=int(round(base-bot)); 
        y0=max(y,0); x1=min(x+gg_.shape[1],W0)
        if draw and x<W0:
            alpha[y0:y+h, x:x1]=np.maximum(alpha[y0:y+h, x:x1], gg_[y0-y:, :x1-x])
        x+=gg_.shape[1]+2
    return x
for items,ht,x,base0,sl in lines:
    e=montar(items,ht,x,base0,sl,1.0,alpha,False)
    fx=min(1.0,(506-x)/(e-2-x))
    while montar(items,ht,x,base0,sl,fx,alpha,False)-2>506: fx-=0.01
    e=montar(items,ht,x,base0,sl,fx,alpha,True)
    print('linha termina em x',e,'fator',round(fx,2))
# apagar letras antigas
lab=src.lab; mask=np.zeros((H0,W0),bool)
for i,sl in enumerate(src.objs,1):
    if sl is None: continue
    h=sl[0].stop-sl[0].start; cx=(sl[1].start+sl[1].stop)/2
    if 296<=cx and 28<=sl[0].start and sl[0].stop<=305 and h<70: mask|=lab==i
mask=ndi.binary_dilation(mask,iterations=3)
clean=cv2.inpaint(rgb.astype(np.uint8),mask.astype(np.uint8)*255,4,cv2.INPAINT_TELEA).astype(float)
ink=np.median(rgb[src.a>0.97],0); print('tinta',ink)
a=np.clip(alpha,0,1)[...,None]
out=clean*(1-a)+ink*a
Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save('analise/fim/p13_pt.png')
