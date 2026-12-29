import sys; sys.path.insert(0,'scripts/fim')
import numpy as np
from PIL import Image
from rect import Band
im=np.asarray(Image.open('analise/fim/p09.png').convert('RGB')).astype(float)
g=im.mean(2)
B={'l1':Band(262,520,lambda x:132-0.25*(x-282),lambda x:155-0.194*(x-282),p=2,href=27),
   'l2':Band(262,560,lambda x:195-0.104*(x-266),lambda x:218-0.068*(x-266),p=2,href=27),
   'l3':Band(246,560,lambda x:255+0.006*(x-266),lambda x:276+0.0625*(x-266),p=2,href=27)}
for k,b in B.items():
    s=b.rect(g); a=np.clip((215-s)/150,0,1)
    Image.fromarray((255-a*255).astype(np.uint8)).resize((a.shape[1]*3,a.shape[0]*3),Image.NEAREST).save('analise/fim/s09_%s.png'%k)
    p=a[b.m:-b.m].sum(0)
    print(k,b.W,' '.join('%d:%d'%(i,v) for i,v in enumerate(p)))
