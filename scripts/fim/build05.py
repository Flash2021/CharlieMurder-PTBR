import sys; sys.path.insert(0,'scripts/fim')
import numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi
from rect import Band
from hand import scale, comb, sheet, rot
rgb=np.asarray(Image.open('analise/fim/p05.png').convert('RGB')).astype(float)
mn=rgb.min(2)
B={'head':Band(0,512,lambda x:311+0.000195*(x-260)**2,lambda x:350+0.00013*(x-260)**2,H=40,m=5,hscale=False),
   'tick':Band(0,512,lambda x:356+0.00017*(x-260)**2,lambda x:367+0.00017*(x-260)**2,H=11,m=2,hscale=False),
   'tab':Band(0,80,lambda x:296-0.08*x,lambda x:310-0.06*x,H=14,m=6,hscale=False)}
WH=np.minimum(np.clip((mn-60)/(225-60),0,1),np.clip((rgb[...,0]-rgb[...,1]+30)/20,0,1))
A={k:np.clip(b.rect(WH),0,1) for k,b in B.items()}
def cut(k,a,b,r0=0,r1=None,thr=0.3,minsz=6,largest=False):
    al=np.zeros_like(A[k]); r1=r1 or al.shape[0]; al[r0:r1,a:b]=A[k][r0:r1,a:b]
    lab,n=ndi.label(al>thr); keep=np.zeros(al.shape,bool)
    best=0
    for i,sl in enumerate(ndi.find_objects(lab),1):
        sz=(lab[sl]==i).sum()
        if largest:
            if sz>best: best=sz; keep=(lab==i)
        elif sz>=minsz: keep|=lab==i
    keep=ndi.binary_dilation(keep,iterations=1); cut.keep=keep
    gl=al*keep; ys=np.nonzero(gl.max(1)>0.05)[0]; xs=np.nonzero(gl.max(0)>0.05)[0]
    return gl[ys[0]:ys[-1]+1, xs[0]:xs[-1]+1]
mh=B['head'].m
H={c:cut('head',a,b,0,mh+40+2) for c,(a,b) in dict(M=(37,64),B=(65,90),I=(92,101),E=(102,126),O=(184,211),C=(213,236),A=(237,262),
     L=(264,285),Y=(285,308),P=(309,331),S=(331,352),E2=(355,376),O2=(386,412),R=(457,481),X=(482,492)).items()}
T_={}
for c,(a,b) in dict(A=(8,19),P=(19,30),O=(30,42),C=(42,54),L=(64,74),Y=(74,86),S=(96,106),E=(107,116),T=(143,153),I=(153,157),
                    F=(181,190),R=(213,224),W=(224,239),H=(272,283),HY=(299,304),M=(309,322),U=(372,383),B=(439,450)).items():
    T_[c]=cut('tick',a,b)
if 'look0' in sys.argv:
    sheet(list(H.values()),'analise/fim/look05h.png',3); sheet(list(T_.values()),'analise/fim/look05t.png',5)
    print({k:v.shape for k,v in H.items()}); print({k:v.shape for k,v in T_.items()})

def stemw(g):
    col=(g>0.5).mean(0); return int((col>0.75).sum())
def F_(E):
    f=E.copy(); sw=stemw(E); h=E.shape[0]; f[int(h*0.75):, sw+1:]=0
    return f[:, :np.nonzero(f.max(0)>0.05)[0][-1]+1]
def U_(O):
    u=O.copy(); h=O.shape[0]; mid=int(h*0.52)
    u[:mid]=u[mid]; return u
def D_(st,O,ov=3):
    r=O[:, O.shape[1]//2-1:]
    st=scale(st,1.0,r.shape[0]/st.shape[0])
    return comb((st,0,0),(r,st.shape[1]-ov,0))
def N_(M):
    w=M.shape[1]; sw=max(2,stemw(M[:, w//2:]) or 3)
    l=M[:, :w//2+1]; r=M[:, w-sw-1:]
    return comb((l,0,0),(r,l.shape[1]-1,0))
def T_b(E,I,f=0.55):
    sw=stemw(E); h=E.shape[0]; bh=max(2,int(h*0.2))
    arm=E[:bh, sw:]; arm=scale(arm,f,1.0)
    st=I
    return comb((arm[:, ::-1],0,0),(st,arm.shape[1]-1,0),(arm,arm.shape[1]+st.shape[1]-5,0))
def Z_(E,I):
    h=E.shape[0]; w=E.shape[1]; bh=max(2,int(h*0.2))
    top=E[:bh]; bot=E[h-bh:]
    st=scale(I,1.0,(h-bh)/I.shape[0]); sh=w-st.shape[1]
    img=Image.fromarray((st*255).astype(np.uint8))
    # cisalhamento: topo vai para a direita
    W=st.shape[1]+sh; Hh=st.shape[0]
    im2=img.transform((W,Hh),Image.AFFINE,(1,sh/Hh,-sh,0,1,0),resample=Image.BICUBIC)
    dg=np.asarray(im2).astype(float)/255
    return comb((top,0,0),(bot,0,h-bh),(dg,0,bh//2))
def til_(O,w,h):
    _h=O.shape[0]; _w=O.shape[1]
    a1=O[:int(_h*0.28), :int(_w*0.62)]; a2=O[int(_h*0.72):, int(_w*0.38):]
    t=comb((a1,0,0),(a2,a1.shape[1]-3,a1.shape[0]-int(a2.shape[0]*0.55)))
    return scale(t,w/t.shape[1],h/t.shape[0])
Hd=dict(H); Hd['F']=F_(H['E']); Hd['U']=U_(H['O']); Hd['D']=D_(H['I'],H['O2']); Hd['Z']=Z_(H['E2'],H['I']); Hd['N']=N_(H['M'])
Hd['T']=T_b(H['E'],H['I'])
Tk=dict(T_); Tk['N']=N_(T_['M']); Tk['D']=D_(T_['I'],T_['O'],1)
if 'look' in sys.argv:
    sheet([Hd[c] for c in 'FUDZNT'],'analise/fim/look05b.png',3); sheet([Tk[c] for c in 'ND'],'analise/fim/look05c.png',6)
if 'look2' in sys.argv:
    for c in 'NT':
        g=Hd[c]; print(c,g.shape,'stemw M right',stemw(H['M'][:, H['M'].shape[1]//2:]))
        for r in range(0,g.shape[0],2): print(''.join(' .:-=+*#%@'[min(9,int(v*10))] for v in g[r]))
# ================= montagem =================
def linha(k, glyphs, gap, u0, base_row, umax=None, fitmax=None):
    f=1.0
    if fitmax:
        tot=sum((g if np.isscalar(g) else g.shape[1]+gap) for g in glyphs)
        if u0+tot>fitmax: f=(fitmax-u0)/tot
    st=np.zeros(A[k].shape[:1]+(A[k].shape[1]+400,)); x=u0
    for g in glyphs:
        if np.isscalar(g): x+=int(round(g*f)); continue
        gg=scale(g,f,1.0) if f<1 else g
        y=base_row-gg.shape[0]
        if y<0: gg=gg[-y:]; y=0
        st[y:y+gg.shape[0], x:x+gg.shape[1]]=np.maximum(st[y:y+gg.shape[0], x:x+gg.shape[1]],gg)
        x+=gg.shape[1]+gap
    print(k,'fator',round(f,2),'termina',x)
    st=st[:, :A[k].shape[1]]
    if umax: st[:, umax:]=0
    return st
def seq(d,txt,alt={}):
    out=[]; seen={}
    for ch in txt:
        if ch==' ': out.append(SP); continue
        n=seen.get(ch,0); seen[ch]=n+1
        key=alt.get(ch,[ch])[n%len(alt.get(ch,[ch]))]
        out.append(d[key])
    return out
# manchete
SP=12; mh=B['head'].m
gH=seq(Hd,'FIM DO APOCALIPSE ZUMBI!',{'O':['O','O2'],'E':['E2'],'!':['X']})
sH=linha('head',gH,2,1,mh+40+1,fitmax=494)
# letreiro (cortado na borda direita como o original)
SP=6
Tk['HY']=np.vstack([Tk['HY'],np.zeros((4,Tk['HY'].shape[1]))])
gT=seq(Tk,'S APOCALIPSES AINDA ASSUSTAM - PREFEITO CHATEADO COM',{'-':['HY']})
mt=B['tick'].m
# hífen fica no meio da altura
sT=linha('tick',gT,1,3,mt+11+1,fitmax=522,umax=497)


# PLANTÃO! na aba (letras da manchete reduzidas; A, N e ! da própria aba)
mtb=B['tab'].m
tb={c:cut('tab',a,b,0,mtb+14+5,largest=True) for c,(a,b) in dict(A=(9,20),N=(39,50)).items()}
if 'looktab' in sys.argv: sheet(list(tb.values()),'analise/fim/look05tab.png',6); print({k:v.shape for k,v in tb.items()})
hh=14
tb={c:scale(v,hh/v.shape[0]) for c,v in tb.items()}
def red(g): return scale(g,hh/g.shape[0])
_t=np.clip(ndi.grey_dilation(til_(H['O'],7,4),size=(2,1))*1.3,0,1)
_a=red(H['A']); Atil=comb((_t,max(0,(_a.shape[1]-7)//2+1),0),(_a,0,5))
gTab=[red(H['P']),red(H['L']),tb['A'],tb['N'],red(Hd['T']),Atil,red(H['O']),red(H['X'])]
sTab=linha('tab',gTab,1,1,mtb+14+1,fitmax=70)
# ---------- limpeza ----------
H0,W0=mn.shape
def oldmask(k,rows,cols):
    al=A[k].copy(); al[:rows[0]]=0; al[rows[1]:]=0; al[:, :cols[0]]=0; al[:, cols[1]:]=0
    mk=ndi.binary_dilation(al>0.2,iterations=1).astype(float)
    m_,ok=B[k].unrect(mk,mn.shape); return (m_>0.3)&ok
mask=oldmask('head',(0,mh+42),(0,494))|oldmask('tick',(0,B['tick'].m+12),(0,512))|oldmask('tab',(0,mtb+14+6),(0,72))
red_=(rgb[...,0]>100)&(rgb[...,1]<110)
mask=ndi.binary_dilation(mask,iterations=1)
ceu=rgb[...,1]>rgb[...,0]+25
mask&=~ceu
clean=cv2.inpaint(rgb.astype(np.uint8),mask.astype(np.uint8)*255,5,cv2.INPAINT_TELEA).astype(float)
Image.fromarray(clean.astype(np.uint8)).save('analise/fim/p05_clean.png')
white=np.median(rgb[(mn>215)&(np.arange(H0)[:,None]>310)],0); print('branco',white)
out=clean.copy()
for k,st in (('head',sH),('tick',sT),('tab',sTab)):
    a,ok=B[k].unrect(st,mn.shape); a=np.clip(a,0,1)[...,None]; out=out*(1-a)+white*a
Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save('analise/fim/p05_pt.png')
