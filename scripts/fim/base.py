import numpy as np
from PIL import Image
im=np.asarray(Image.open('analise/fim/p09.png').convert('RGB')).astype(float)
g=im.mean(2); sat=im.max(2)-im.min(2)
ink=(g<120)&(sat<40)
for name,(y0,y1) in {'l2':(175,230),'l3':(232,305),'l1':(85,165)}.items():
    print(name)
    for x in range(250,512,8):
        col=ink[y0:y1,x:x+8].any(1)
        ys=np.nonzero(col)[0]
        if len(ys): print(' x',x,'top',y0+ys[0],'bot',y0+ys[-1])
