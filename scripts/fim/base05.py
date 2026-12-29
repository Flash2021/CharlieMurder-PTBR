import numpy as np
from PIL import Image
im=np.asarray(Image.open('analise/fim/p05.png').convert('RGB')).astype(float)
red=(im[...,0]>110)&(im[...,1]<90)
w=(im.min(2)>170)
# letras = branco com vermelho acima e abaixo na mesma coluna (dentro da faixa)
for name,(y0,y1) in {'head':(300,362),'tick':(356,384)}.items():
    print(name)
    for x in range(0,512,12):
        sub=w[y0:y1,x:x+12]; rr=red[y0:y1,x:x+12].any(1)
        ry=np.nonzero(rr)[0]
        if not len(ry): continue
        lo,hi=ry[0],ry[-1]
        ys=np.nonzero(sub[lo:hi+1].any(1))[0]
        if len(ys): print('  x%3d red %d-%d  letra %d-%d'%(x,y0+lo,y0+hi,y0+lo+ys[0],y0+lo+ys[-1]))
