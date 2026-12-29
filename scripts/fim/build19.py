import sys; sys.path.insert(0,'scripts/fim')
import numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi
from rect import Band
from hand import scale, comb, sheet, rot
rgb=np.asarray(Image.open('analise/fim/p19.png').convert('RGB')).astype(float); g=rgb.mean(2)
B={'th':Band(165,325,lambda x:95-0.075*(x-175),lambda x:135-0.115*(x-175),H=40,m=6,hscale=False),
   'fo':Band(215,300,lambda x:174,lambda x:208,H=34,m=6,hscale=False),
   'pl':Band(185,355,lambda x:262-0.02*(x-195),lambda x:306-0.08*(x-195),H=42,m=6,hscale=False)}
BG,INK=235,30
A={k:np.clip((BG-b.rect(g))/(BG-INK),0,1) for k,b in B.items()}
def cut(k,a,b,r0=None,r1=None):
    al=A[k].copy(); m=B[k].m; H=B[k].H
    r0=m-3 if r0 is None else r0; r1=m+H+3 if r1 is None else r1
    al[:max(r0,0)]=0; al[r1:]=0
    lab,n=ndi.label(al>0.3)
    keep=np.zeros(al.shape,bool)
    for i,sl in enumerate(ndi.find_objects(lab),1):
        ys,xs=np.nonzero(lab[sl]==i); cx=xs.mean()+sl[1].start
        w=sl[1].stop-sl[1].start
        borda=sl[0].start<=max(r0,0) or sl[0].stop>=min(r1,al.shape[0])
        if borda and w>(b-a)*1.6: continue          # contorno da faixa
        if (a<=cx<b) or w>(b-a)*1.3: keep|=lab==i
    keep=ndi.binary_dilation(keep,iterations=1)
    keep[:, :a]=False; keep[:, b:]=False
    gl=(al*keep)
    ys=np.nonzero(gl.max(1)>0.05)[0]; xs=np.nonzero(gl.max(0)>0.05)[0]
    if len(ys)==0: print("VAZIO",k,a,b); return np.zeros((2,2)),0,a
    return gl[ys[0]:ys[-1]+1, xs[0]:xs[-1]+1], ys[0], xs[0]
def cut2(k,a,b,r0,r1,minsz=25,largest=False):
    cut2._best=0
    al=np.zeros_like(A[k]); al[r0:r1,a:b]=A[k][r0:r1,a:b]
    lab,n=ndi.label(al>0.3); keep=np.zeros(al.shape,bool)
    for i,sl in enumerate(ndi.find_objects(lab),1):
        sz=(lab[sl]==i).sum(); h=sl[0].stop-sl[0].start; w=sl[1].stop-sl[1].start
        if sz<minsz: continue
        if h<6 and w>0.7*(b-a): continue
        if largest:
            if sz>=getattr(cut2,'_best',0): cut2._best=sz; keep[:]=False; keep|=lab==i
            continue
        keep|=lab==i
    keep=ndi.binary_dilation(keep,iterations=1)
    cut2.keep=keep
    gl=al*keep; ys=np.nonzero(gl.max(1)>0.05)[0]; xs=np.nonzero(gl.max(0)>0.05)[0]
    return gl[ys[0]:ys[-1]+1, xs[0]:xs[-1]+1]
m=6
O=cut2('fo',26,51,m-3,m+34+3); R=cut2('fo',51,80,m-3,m+34+3); F=cut2('fo',6,26,m-3,m+34+3)
P=cut2('pl',8,32,12,m+42+4); I=cut2('pl',106,119,1,44,largest=True); G=cut2('pl',143,167,9,m+42+4,largest=True)
At=cut2('th',51,80,m-2,m+40+3); T=cut2('th',6,30,m-2,m+40+3)
if 'look' in sys.argv: sheet([O,R,F,P,I,G,At,T],'analise/fim/look19.png',3)
# --- letras montadas a partir das do prÃ³prio painel ---
def norm(g,h): return scale(g,h/g.shape[0])
Hh=40
Rn=norm(R,Hh); mid=int(Rn.shape[0]*0.53)
top=Rn[:mid]; Bb=np.vstack([top, top[::-1]]); Bb=scale(Bb,1.0,Hh/Bb.shape[0])
In=norm(I,Hh); On=norm(O,Hh)
c=int(np.argmax(In.sum(0)))
Dd=comb((In[:, :c+3],0,0),(On[:, On.shape[1]//2-1:],c-1,0))
Jst=In[:int(Hh*0.80)]
Jst[int(Hh*0.80)-6:, :max(0,c-3)]=0
hook=On[int(Hh*0.66):, :On.shape[1]//2+2]
Jj=comb((Jst,max(0,hook.shape[1]-c-3),0),(hook,0,Hh-hook.shape[0]))
if 'look' in sys.argv: sheet([Bb,Dd,Jj,norm(G,Hh),norm(At,Hh),norm(P,Hh)],'analise/fim/look19b.png',3)

# --- máscara das letras antigas (coords da faixa) ---
OLD={'th':[(6,30,m),(29,52,m-1),(51,80,m-2),(79,111,m-1),(110,128,m-1),(127,152,m-1)],
     'fo':[(6,26,m-1),(26,51,m-2),(51,80,m-1)],
     'pl':[(8,32,11),(32,59,9),(59,84,3),(84,108,1),(106,119,1),(119,143,3),(143,167,9)]}
RR={'th':(m-2,m+42),'fo':(m-3,m+36),'pl':(3,45)}
H0,W0=g.shape
mask=np.zeros((H0,W0),bool)
for k,lst in OLD.items():
    km=np.zeros(A[k].shape)
    for a,b,r0 in lst:
        cut2(k,a,b,r0,RR[k][1],minsz=10); km=np.maximum(km,cut2.keep)
    mm,ok=B[k].unrect(km,g.shape); mask|=(mm>0.3)&ok
letras=mask.copy()
mask=ndi.binary_dilation(mask,iterations=2)
escuro=(g<120)&~ndi.binary_dilation(letras,iterations=1)
mask&=~escuro
ov=rgb.copy(); ov[mask]=ov[mask]*0.5+np.array([255,0,0])*0.5; Image.fromarray(ov.astype(np.uint8)).crop((150,70,350,320)).resize((600,750),Image.NEAREST).save('analise/fim/mask19.png')
clean=cv2.inpaint(rgb.astype(np.uint8),mask.astype(np.uint8)*255,2,cv2.INPAINT_NS).astype(float)
Image.fromarray(clean.astype(np.uint8)).save('analise/fim/p19_clean.png')
# --- texto novo ---
def linha(k, letters, hgt, u0, umax=None, center=None, gap=1):
    gs=[norm(x,hgt) for x in letters]
    tot=sum(x.shape[1] for x in gs)+gap*(len(gs)-1)
    f=1.0
    if umax is not None and u0+tot>umax: f=(umax-u0)/tot
    gs=[scale(x,f,1.0) for x in gs]; tot=sum(x.shape[1] for x in gs)+gap*(len(gs)-1)
    if center is not None: u0=int(center-tot/2)
    st=np.zeros(A[k].shape); x=u0; base=B[k].m+B[k].H
    for i,gl in enumerate(gs):
        y=base-gl.shape[0]+(1 if i%2 else 0)
        st[y:y+gl.shape[0], x:x+gl.shape[1]]=np.maximum(st[y:y+gl.shape[0], x:x+gl.shape[1]],gl)
        x+=gl.shape[1]+gap
    print(k,'fator',round(f,2),'u',u0,'-',x)
    return st
Pn=P
NEW={'th':linha('th',[O,Bb,R,I,G,At,Dd,O],40,4,umax=156),
     'fo':linha('fo',[Pn,O,R],34,0,center=43),
     'pl':linha('pl',[Jj,O,G,At,R],42,0,center=88)}
ink=np.array([12.,12,12])
out=clean.copy()
for k,st in NEW.items():
    a,ok=B[k].unrect(st,g.shape); a=np.clip(a,0,1)[...,None]; out=out*(1-a)+ink*a
Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save('analise/fim/p19_pt.png')
# ===== "the" / "end."  ->  "o" / "fim." =====
pan=out.copy()
L8=Image.fromarray(g.astype(np.uint8))
def rcrop(box,ang):
    c=np.asarray(L8.crop(box).rotate(ang,resample=Image.BICUBIC,fillcolor=255)).astype(float)
    return c, np.clip((235-c)/(235-30),0,1)
def back(arr,ang):
    im=Image.fromarray((np.clip(arr,0,1)*255).astype(np.uint8)).rotate(-ang,resample=Image.BICUBIC,fillcolor=0)
    return np.asarray(im).astype(float)/255
bT,aT=(20,100,100,170),-27; bE,aE=(420,95,500,165),30
cT,alT=rcrop(bT,aT); cE,alE=rcrop(bE,aE)
def comps(c,boxes,thr=110):
    lab,n=ndi.label(c<thr); keep=np.zeros(c.shape,bool)
    for i,sl in enumerate(ndi.find_objects(lab),1):
        for (x0,x1,y0,y1) in boxes:
            if sl[1].start>=x0 and sl[1].stop<=x1 and sl[0].start>=y0 and sl[0].stop<=y1: keep|=lab==i
    return ndi.binary_dilation(keep,iterations=1)
kT=comps(cT,[(5,26,15,50),(24,38,15,46),(34,55,22,46)])
kE=comps(cE,[(20,65,18,55),(63,71,42,51)])
def crop(al,keep,x0,x1,y0,y1):
    a=(al*keep)[y0:y1,x0:x1]; ys=np.nonzero(a.max(1)>0.05)[0]; xs=np.nonzero(a.max(0)>0.05)[0]
    return a[ys[0]:ys[-1]+1, xs[0]:xs[-1]+1]
t_=crop(alT,kT,7,25,17,48); h_=crop(alT,kT,26,30,30,45)
n_=crop(alE,kE,36,49,28,47); dot=crop(alE,kE,64,70,43,50)
eL=crop(alE,kE,24,31,29,47); eL[6:10,3:]=0; o_=comb((eL,0,0),(eL[:, ::-1],eL.shape[1]-2,0))
# f = t + arco do n no alto da haste
ct=int(np.argmax(t_.sum(0)))
arco=n_[:6, n_.shape[1]//2-1:]
f_=comb((t_,0,3),(arco,ct-1,0))
f_[:5, :max(0,ct-2)]=0
i_=comb((dot,0,0),(h_,max(0,(dot.shape[1]-h_.shape[1])//2),dot.shape[0]+2))
m_=comb((n_,0,0),(n_[:, 3:],n_.shape[1]-4,0))
def poe(canvas,gl,x,base):
    y=base-gl.shape[0]; canvas[y:y+gl.shape[0],x:x+gl.shape[1]]=np.maximum(canvas[y:y+gl.shape[0],x:x+gl.shape[1]],gl); return x+gl.shape[1]+1
nE=np.zeros(alE.shape); x=24; base=49
x=poe(nE,f_,x,base); x=poe(nE,i_,x,base); x=poe(nE,m_,x,base); x=poe(nE,dot,x+1,base)
print('fim. termina em',x,'de',alE.shape[1])
nT=np.zeros(alT.shape); poe(nT,o_,24,44)
if 'look' in sys.argv: sheet([f_,i_,m_,o_,nE[15:55,15:],nT[15:55,15:60]],'analise/fim/look19d.png',6)
mask2=np.zeros(g.shape,bool); A2=np.zeros(g.shape)
for (bx,ang,kk,nn) in ((bT,aT,kT,nT),(bE,aE,kE,nE)):
    mk=back(ndi.binary_dilation(kk,iterations=1).astype(float),ang)>0.3
    mask2[bx[1]:bx[3],bx[0]:bx[2]]|=mk
    A2[bx[1]:bx[3],bx[0]:bx[2]]=np.maximum(A2[bx[1]:bx[3],bx[0]:bx[2]],back(nn,ang))
escuro2=(g<110)&~ndi.binary_dilation(mask2,iterations=0) if False else None
pan=cv2.inpaint(np.clip(pan,0,255).astype(np.uint8),mask2.astype(np.uint8)*255,2,cv2.INPAINT_NS).astype(float)
a=A2[...,None]; pan=pan*(1-a)+ink*a
Image.fromarray(np.clip(pan,0,255).astype(np.uint8)).save('analise/fim/p19_pt.png')
