# junta os painéis traduzidos na textura gfx/credits_good (4x5 painéis de 512x384)
import numpy as np
from PIL import Image
base=Image.open('imagens/original_en/gfx_credits_good.png').convert('RGBA')
arr=np.asarray(base).copy()
for i in (5,7,9,13,19):
    c,r=i%4,i//4
    p=np.asarray(Image.open('analise/fim/p%02d_pt.png'%i).convert('RGB'))
    s0=np.asarray(Image.open('analise/fim/p%02d.png'%i).convert('RGB'))
    mud=(p!=s0).any(2)                        # só o que o script mexeu
    reg=arr[r*384:(r+1)*384, c*512:(c+1)*512, :3]
    reg[mud]=p[mud]
    print(i,'pixels trocados',mud.sum())
out=Image.fromarray(arr,'RGBA'); out.save('analise/fim/gfx_credits_good_pt.png')
# conferência: o que mudou fica só dentro dos 5 painéis
o=np.asarray(base).astype(int); d=np.abs(o-arr.astype(int)).sum(2)>0
ys,xs=np.nonzero(d); pans=set((y//384)*4+(x//512) for y,x in zip(ys[::50],xs[::50]))
print('painéis alterados:',sorted(pans))
# alfa original preservado
print('alfa igual:',(o[...,3]==arr[...,3]).all())
