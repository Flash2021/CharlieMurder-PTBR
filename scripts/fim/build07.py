import sys; sys.path.insert(0,'scripts/fim')
import numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi
from hand import scale, comb, sheet
rgb=np.asarray(Image.open('analise/fim/p07.png').convert('RGB')).astype(float); g=rgb.mean(2)
AL=np.clip((g-45)/(200-45),0,1)
H0,W0=g.shape
def comp(x0,x1,y0,y1,thr=110,minsz=4):
    """componentes claros com bbox dentro da caixa"""
    lab,n=ndi.label(g>thr); keep=np.zeros(g.shape,bool)
    for i,sl in enumerate(ndi.find_objects(lab),1):
        if sl[1].start>=x0 and sl[1].stop<=x1 and sl[0].start>=y0 and sl[0].stop<=y1 and (lab[sl]==i).sum()>=minsz: keep|=lab==i
    keep=ndi.binary_dilation(keep,iterations=1)
    a=(AL*keep)[y0:y1,x0:x1]; return a, keep
def trim(a):
    ys=np.nonzero(a.max(1)>0.05)[0]; xs=np.nonzero(a.max(0)>0.05)[0]
    return a[ys[0]:ys[-1]+1, xs[0]:xs[-1]+1]
# ---------- título ----------
C,_=comp(186,214,57,85); o,_=comp(211,230,69,84); m,_=comp(229,250,66,84); e,_=comp(247,262,68,84)
b,_=comp(260,279,58,81); a,_=comp(278,295,70,82)
P,_=comp(209,229,86,114); L,_=comp(231,252,90,111); A,_=comp(250,270,88,113); EX,_=comp(297,304,87,112)
C,o,m,e,b,a,P,L,A,EX=[trim(x) for x in (C,o,m,e,b,a,P,L,A,EX)]
# letras montadas
sw=5
l_=b[:, :sw+1]                                   # haste do b
n_=comb((m[:, :9],0,0),(m[:, 13:],8,0))         # m sem o terço do meio
d_=b[:, ::-1]                                    # b espelhado
Pp=scale(P,C.shape[0]/P.shape[0])
V_=A.copy(); V_[12:16,5:9]=0; V_=trim(V_[::-1])
cl=C[:, :C.shape[1]//2+1]; O_=comb((cl,0,0),(cl[:, ::-1],cl.shape[1]-2,0)); O_=scale(O_,L.shape[0]*1.08/O_.shape[0])
Ls=L[:, :6]; foot=L[-6:, :]
T_=comb((foot,0,0),(Ls[:-4],foot.shape[1]//2-3,3))
if 'look' in sys.argv: sheet([Pp,l_,a,n_,o,d_,e,V_,O_,L,T_,A,EX],'analise/fim/look07.png',4)
# ---------- lista (letras pequenas: fatias de coluna com linha de base comum) ----------
BL={'L1':142,'L2':155,'L3':171,'L5':164,'L6':175}
def fat(ln,x0,x1,up=11,dn=3):
    bl=BL[ln]; return AL[bl-up:bl+dn, x0:x1].copy()
G={ 'one':fat('L1',160,167),'P':fat('L1',169,174),'r':fat('L1',174,179),'a1':fat('L1',179,186),'c':fat('L1',186,191),
    't':fat('L1',191,197),'i':fat('L1',198,201),'c2':fat('L1',201,207),
    'two':fat('L2',157,171),'e':fat('L2',185,191),'i2':fat('L2',210,214),
    'three':fat('L3',159,171),'o':fat('L3',187,193),'n':fat('L3',201,209),'TV':fat('L3',213,230),'V':fat('L3',220,230),
    'four':fat('L5',266,277),'S':fat('L5',285,295),'e3':fat('L5',295,301),'l':fat('L5',301,304),'s':fat('L5',326,333),'h':fat('L5',333,338),'t2':fat('L5',345,352),
    'five':fat('L6',268,278),'Famo':fat('L6',284,316),'s3':fat('L6',319,327),'o3':fat('L6',310,316),'ex':fat('L6',328,341),'F':fat('L6',286,294),'a':fat('L6',294,300),'m':fat('L6',301,310),'o2':fat('L6',310,316),'s2':fat('L6',322,327),'ex3':fat('L6',328,341)}
def xh(gl,f):  # reduz para altura-x mantendo a linha de base
    h,w=gl.shape; s=scale(gl,f,f); out=np.zeros((h,s.shape[1])); out[h-s.shape[0]-0:, :]=s[:h]; 
    return out
# z = algarismo 2 reduzido; w = dois v (V reduzido)
dn=3
z_=xh(G['two'][:, 2:12],0.62); z_=np.vstack([np.zeros((0,z_.shape[1])),z_]); z_=np.roll(z_,-dn+1,0)
v_=xh(G['V'],0.62); v_=np.roll(v_,-dn+1,0)
w_=comb((v_,0,0),(v_,v_.shape[1]-3,0))
d_s=comb((G['o'],0,0),(G['l'],G['o'].shape[1]-2,0))
m_s=comb((G['n'],0,0),(G['n'][:, 2:],G['n'].shape[1]-3,0))
SPc='SP'
def montar(seq,gap=0):
    parts=[]
    for k in seq:
        if isinstance(k,str) and k=='SP': parts.append(np.zeros((14,3))); continue
        parts.append(k if isinstance(k,np.ndarray) else G[k])
    W=sum(p.shape[1] for p in parts)+gap*len(parts); out=np.zeros((14,W)); x=0
    for p in parts:
        out[:, x:x+p.shape[1]]=np.maximum(out[:, x:x+p.shape[1]],p[:14]); x+=p.shape[1]+gap
    return out[:, :x]
NOVO={
 'L1':(160,montar(['one','SP','P','r','a1','t','i','c2','a1','r'])),
 'L2':(157,montar(['two','SP',G['F'],'a1',z_,'e','r','SP','s','h','o',w_])),
 'L3':(159,montar(['three','SP','S','a1','i2','r','SP','n','a1','SP','TV'])),
 'L5':(266,montar(['four','SP','V','e3','n',d_s,'e','r','SP','c','a1',m_s,'i2','s','e3','t2','a1','s'])),
 'L6':(268,montar(['five','SP','Famo','s3','o3','s3','ex'])),
}
for k,(x,im) in NOVO.items(): print(k,'de',x,'até',x+im.shape[1])
if 'look' in sys.argv: sheet([v[1] for v in NOVO.values()],'analise/fim/look07l.png',5)
# ---------- título montado ----------
def linha_t(glyphs, x0, base, gap=1):
    Hm=max(gl.shape[0] for gl in glyphs if not np.isscalar(gl))
    W=sum((gl if np.isscalar(gl) else gl.shape[1]+gap) for gl in glyphs)
    out=np.zeros((Hm,int(W))); x=0
    for gl in glyphs:
        if np.isscalar(gl): x+=gl; continue
        out[Hm-gl.shape[0]:, x:x+gl.shape[1]]=np.maximum(out[Hm-gl.shape[0]:, x:x+gl.shape[1]],gl); x+=gl.shape[1]+gap
    return x0, base-Hm, out
# "Plano de": o 'P' desce como o C; descendente nenhum
t1=linha_t([Pp,l_,a,n_,o,7,d_,e],188,83)
t2=linha_t([V_,O_,L,T_,A,3,EX],205,112)
# ---------- limpeza ----------
mask=np.zeros(g.shape,bool)
for (x0,x1,y0,y1) in [(186,320,57,85),(209,305,86,114),(158,232,131,174),(264,360,152,178)]:
    _,k=comp(x0,x1,y0,y1,thr=80,minsz=3); mask|=k
mask=ndi.binary_dilation(mask,iterations=1)
clean=cv2.inpaint(rgb.astype(np.uint8),mask.astype(np.uint8)*255,3,cv2.INPAINT_TELEA).astype(float)
Image.fromarray(clean.astype(np.uint8)).save('analise/fim/p07_clean.png')
giz=np.median(rgb[AL>0.95],0); print('giz',giz)
ALN=np.zeros(g.shape)
def poe(x,y,im):
    h,w=im.shape; ALN[y:y+h,x:x+w]=np.maximum(ALN[y:y+h,x:x+w],im)
poe(*t1); poe(*t2)
for k,(x,im) in NOVO.items(): poe(x,BL[k]-11,im)
a_=ALN[...,None]
out=clean*(1-a_)+np.maximum(clean,np.array([212.,210,212]))*a_
Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save('analise/fim/p07_pt.png')
if 'lookl' in sys.argv:
    sheet([G[k] for k in ['S','a1','i2','r','n','TV','Famo','s3','o3','ex']],'analise/fim/look07s.png',8)
