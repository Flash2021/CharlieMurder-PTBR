import sys; sys.path.insert(0,'scripts/fim')
import numpy as np
from PIL import Image, ImageDraw
from rect import Band
rgb=np.asarray(Image.open('analise/fim/p05.png').convert('RGB')).astype(float)
mn=rgb.min(2)
B={'head':Band(0,512,lambda x:311+0.000195*(x-260)**2,lambda x:350+0.00013*(x-260)**2,H=40,m=5,hscale=False),
   'tick':Band(0,512,lambda x:356+0.00017*(x-260)**2,lambda x:367+0.00017*(x-260)**2,H=11,m=3,hscale=False),
   'tab':Band(0,80,lambda x:289-0.12*x,lambda x:304-0.12*x,H=15,m=4,hscale=False)}
for k,b in B.items():
    a=np.clip((b.rect(mn)-60)/(225-60),0,1); S=3 if k!='tick' else 4
    im=Image.fromarray((255-a*255).astype(np.uint8)).resize((a.shape[1]*S,a.shape[0]*S),Image.NEAREST).convert('RGB')
    d=ImageDraw.Draw(im)
    for x in range(0,a.shape[1],10):
        d.line([(x*S,0),(x*S,5 if x%50 else 12)],fill=(255,0,0))
        if x%50==0: d.text((x*S+2,0),str(x),fill=(255,0,0))
    im.save('analise/fim/s05_%s.png'%k)
for k,b in B.items():
    a=np.clip((b.rect(mn)-60)/(225-60),0,1)[b.m:-b.m]
    p=(a>0.5).sum(0); segs=[];s=None
    for i,v in enumerate(p):
        if v>0 and s is None: s=i
        if v==0 and s is not None: segs.append((s,i)); s=None
    if s is not None: segs.append((s,len(p)))
    print(k,segs)
