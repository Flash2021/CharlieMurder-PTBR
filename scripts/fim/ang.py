import numpy as np, sys
from PIL import Image
im=np.asarray(Image.open('analise/fim/p09.png').convert('RGB')).astype(float)
g=im.mean(2); sat=im.max(2)-im.min(2)
ink=np.clip((200-g)/140,0,1)*(sat<40)
ink[:95]=0; ink[300:]=0; ink[:, :255]=0
for th in np.arange(-6,6.1,0.5):
    r=np.asarray(Image.fromarray((ink*255).astype(np.uint8)).rotate(th,resample=Image.BILINEAR,center=(380,200))).astype(float)
    prof=r[:,270:480].sum(1)
    print(round(th,1), round((prof**2).sum()/1e6,1))
