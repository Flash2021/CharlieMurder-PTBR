import sys; sys.path.insert(0,'scripts/fim')
import numpy as np
from PIL import Image
from rect import *
im=np.asarray(Image.open('analise/fim/p09.png').convert('RGB')).astype(float)
g=im.mean(2)
L={'l2':(255,512,lambda x:195-0.104*(x-266),lambda x:218-0.068*(x-266),30,4),
   'l3':(240,512,lambda x:256+0.006*(x-266),lambda x:276+0.0625*(x-266),32,4)}
for k,(x0,x1,t,b,H,m) in L.items():
    s=rectify(g,x0,x1,t,b,H,m)
    a=np.clip((215-s)/150,0,1)
    Image.fromarray((255-a*255).astype(np.uint8)).resize(((x1-x0)*3,(H+2*m)*3),Image.NEAREST).save('analise/fim/s09_%s.png'%k)
    print(k,[(x0+p,x0+q) for p,q in segs(a[m:-m],0.4)])
from PIL import ImageDraw
k='l3';x0,x1,t,b,H,m=L[k]
