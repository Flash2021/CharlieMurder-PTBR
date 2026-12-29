import sys; sys.path.insert(0,'scripts/fim')
import numpy as np
from PIL import Image
from rect import Band
rgb=np.asarray(Image.open('analise/fim/p19.png').convert('RGB')).astype(float); g=rgb.mean(2)
B={'th':Band(165,325,lambda x:95-0.075*(x-175),lambda x:135-0.115*(x-175),H=40,m=6,hscale=False),
   'fo':Band(215,300,lambda x:174,lambda x:208,H=34,m=6,hscale=False),
   'pl':Band(185,355,lambda x:262-0.02*(x-195),lambda x:306-0.08*(x-195),H=42,m=6,hscale=False)}
for k,b in B.items():
    s=b.rect(g); Image.fromarray(s.astype(np.uint8)).resize((s.shape[1]*4,s.shape[0]*4),Image.NEAREST).save('analise/fim/s19_%s.png'%k)
    import subprocess
