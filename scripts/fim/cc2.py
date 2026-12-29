# cc2.py painel y0 y1 x0 x1 thr  (tinta CLARA)
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
im=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float)
y0,y1,x0,x1=map(int,sys.argv[2:6]); thr=float(sys.argv[6])
g=im.mean(2)[y0:y1,x0:x1]
lab,n=ndi.label(g>thr)
r=[]
for i,sl in enumerate(ndi.find_objects(lab),1):
    sz=(lab[sl]==i).sum()
    if sz>=4: r.append((sl[1].start+x0,sl[1].stop+x0,sl[0].start+y0,sl[0].stop+y0,sz))
for t in sorted(r): print('x%d-%d y%d-%d n%d'%t)
