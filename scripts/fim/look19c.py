import sys; sys.path.insert(0,'scripts/fim')
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
a=Image.open('analise/fim/p19.png').convert('L')
for nm,box,ang in (('the',(20,100,100,170),-27),('end',(420,95,500,165),30)):
    c=np.asarray(a.crop(box).rotate(ang,resample=Image.BICUBIC,fillcolor=255)).astype(float)
    lab,n=ndi.label(c<110)
    print(nm)
    for i,sl in enumerate(ndi.find_objects(lab),1):
        sz=(lab[sl]==i).sum()
        if sz>4: print('  x%d-%d y%d-%d n%d'%(sl[1].start,sl[1].stop,sl[0].start,sl[0].stop,sz))
