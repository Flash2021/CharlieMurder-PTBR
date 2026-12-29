import sys; sys.path.insert(0,'scripts/fim')
import numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi
from rect import Band
from glyph import extract, layout, fit
src=np.asarray(Image.open('analise/fim/p09.png').convert('RGB')).astype(float)
g=src.mean(2); sat=src.max(2)-src.min(2)
HH=40; K=HH/30
B={'l1':Band(262,520,lambda x:132-0.25*(x-282),lambda x:155-0.194*(x-282),p=2,href=27,H=HH,m=7),
   'l2':Band(262,560,lambda x:195-0.104*(x-266),lambda x:218-0.068*(x-266),p=2,href=27,H=HH,m=7),
   'l3':Band(246,560,lambda x:255+0.006*(x-266),lambda x:276+0.0625*(x-266),p=2,href=27,H=HH,m=7)}
A={k:np.clip((215-b.rect(g))/150,0,1) for k,b in B.items()}
G={'l1':dict(C=(3,19),H=(21,40),A=(41,58),R=(59,76),L=(77,91),I=(92,99),E=(99,115),M=(122,142),U=(143,159),D=(177,194)),
   'l2':dict(B=(10,27),E=(27,43),N=(44,61),F=(79,92),I=(94,101),T=(100,116),C=(124,142),O=(142,163)),
   'l3':dict(N=(23,43),D=(44,64),W=(71,98),O=(98,119),R=(120,138),S=(181,198),U=(199,218),F=(218,234),I=(281,288))}
def gl(line,ch): a,b=G[line][ch]; return extract(A[line],int(a*K),int(b*K))
def word(spec):  # spec: lista de (linha,letra) ou espaço
    return [int(round(s*K)) if np.isscalar(s) else gl(*s) for s in spec]
L2=[('l3','S'),('l1','H'),('l2','O'),('l3','W'),10]+[('l2',c) for c in 'BENEFIC']+[('l2','E'),('l2','N'),('l2','T'),('l2','E')]
L3=[('l3','F'),('l3','I'),('l1','M'),9,('l3','D'),('l1','A'),9,('l3','D'),('l3','O'),('l3','R'),9,('l3','D'),('l3','O'),9,('l1','M'),('l3','U'),('l3','N'),('l3','D'),('l3','O')]
g2,f2=fit(word(L2),1,int(10*K),B['l2'].u_of_x(503)); s2,e2=layout(g2,1,int(10*K),B['l2'].W)
g3,f3=fit(word(L3),1,int(4*K),B['l3'].u_of_x(506)); s3,e3=layout(g3,1,int(4*K),B['l3'].W)
print('fatores',f2,f3)
print('fim u l2',e2,'x',B['l2'].x_of_u(e2),' l3',e3,'x',B['l3'].x_of_u(e3))
# limpeza do texto antigo nas linhas 2 e 3
mask=np.zeros(g.shape,bool)
for k in ('l2','l3'):
    b=B[k]; inkstrip=(A[k]>0.06).astype(float)
    inkstrip[:, :2]=inkstrip[:, :2]  # nada
    m,ok=b.unrect(inkstrip,g.shape); mask|=(m>0.2)&ok
mask&=(sat<45)
mask[:, :247]=False   # não mexer na borda esquerda do painel
mask=ndi.binary_dilation(mask,iterations=2)
clean=cv2.inpaint(src.astype(np.uint8),mask.astype(np.uint8)*255,5,cv2.INPAINT_TELEA).astype(float)
ink=np.median(src[(np.clip((215-g)/150,0,1)>0.95)&(sat<30)&(np.arange(g.shape[0])[:,None]>170)],0)
print('cor da tinta',ink)
ink=np.array([45.,44,42]); out=clean.copy()
for k,s in (('l2',s2),('l3',s3)):
    a,ok=B[k].unrect(s,g.shape); a=np.clip(a,0,1)[...,None]
    out=out*(1-a)+ink*a
Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save('analise/fim/p09_pt.png')
Image.fromarray(clean.astype(np.uint8)).save('analise/fim/p09_clean.png')
