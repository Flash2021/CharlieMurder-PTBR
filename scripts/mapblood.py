# mapblood.py : pichação "CHARLIE'S / GUILTY" -> "CHARLIE / CULPADO" com letras do próprio original
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import os; R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace(os.sep,'/')+'/'; B=R+'analise/'; os.makedirs(B+'ban',exist_ok=True); os.makedirs(B+'blood',exist_ok=True)
src=np.array(Image.open(R+'imagens/original_en/gfx_mapblood.png')).astype(np.float32)
CH=(4,601,610,219); GU=(2,822,485,197)   # celulas (x,y,w,h) do master.zcm
def cut(cell,x0,x1,y0=0,y1=None,erase=()):
    cx,cy,cw,chh=cell; y1=chh if y1 is None else y1
    a=src[cy+y0:cy+y1, cx+x0:cx+x1,3].copy()
    m=Image.new('L',(x1-x0,y1-y0),255); d=ImageDraw.Draw(m)
    for poly in erase: d.polygon([(x-x0,y-y0) for x,y in poly],fill=0)
    if erase: m=m.filter(ImageFilter.GaussianBlur(4))
    return a*np.array(m,np.float32)/255.0
def sc(a,sx,sy=None):
    sy=sx if sy is None else sy; h,w=a.shape
    return np.array(Image.fromarray(a.clip(0,255).astype(np.uint8),'L').resize((max(1,round(w*sx)),max(1,round(h*sy))),Image.LANCZOS)).astype(np.float32)
def place(canvas,a,x,y):
    h,w=a.shape; H,W=canvas.shape
    x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h)
    canvas[y0:y1,x0:x1]=np.maximum(canvas[y0:y1,x0:x1],a[y0-y:y1-y,x0-x:x1-x])
k=197/219
C =sc(cut(CH,0,104),k)
# P = haste+bojo do R (sem a perna) + escorridos copiados da parte de baixo do U
Pr=cut(CH,222,304, erase=[[(247,100),(304,100),(304,219),(247,219)]])
P=sc(Pr,k)
gote=cut(GU,128,214,118,197)
place(P,gote,18,112); place(P,cut(GU,20,80,100,197),8,96)
# A = duas pernas feitas com a haste do T (giradas) + travessao do T + escorridos do U
def rot(a,ang):
    im=Image.fromarray(a.clip(0,255).astype(np.uint8),'L').rotate(ang,resample=Image.BICUBIC,expand=True)
    return np.array(im).astype(np.float32)
haste=cut(GU,334,360,40,124)
A=np.zeros((197,96),np.float32)
haste=sc(haste,1.0,1.45)
haste[-14:]*=np.linspace(1,0,14)[:,None]
pe=rot(haste,-16); pd=rot(haste,16)
place(A,pe,4,26); place(A,pd,A.shape[1]-pd.shape[1]-4,26)
barra=cut(GU,300,334,34,60); place(A,sc(barra,1.35,0.9),16,88)
place(A,cut(GU,128,214,122,197)[:, :86],6,118)
U =cut(GU,120,208)
Lt=cut(GU,236,328, erase=[[(292,0),(328,0),(328,72),(292,72)]])
I =cut(GU,203,236)
Cm=C[:, ::-1]
D=np.zeros((197,int(C.shape[1]*0.9)+20),np.float32); place(D,I,-4,0); place(D,sc(Cm,0.85,1.0)[:, :],8,0)
O=np.zeros((197,C.shape[1]+6),np.float32); hw=C.shape[1]//2+6
place(O,C[:, :hw],0,0); place(O,Cm[:, -hw-6:],C.shape[1]-hw,0)
def word(parts,W,H,gap=-6):
    tot=sum(p.shape[1] for p,_ in parts)+gap*(len(parts)-1)+sum(dx for _,dx in parts)
    cv=np.zeros((H,tot+20),np.float32); x=10
    for p,dx in parts: x+=dx; place(cv,p,x,0); x+=p.shape[1]+gap
    ys,xs=np.nonzero(cv>6); cv=cv[:, xs.min():xs.max()+1]
    s=min(1.0,(W-6)/cv.shape[1]); cv=sc(cv,s,1.0) if s<1 else cv
    o=np.zeros((H,W),np.float32); place(o,cv,(W-cv.shape[1])//2,0); return o
out=src.copy()
ch=src[CH[1]:CH[1]+CH[3],CH[0]:CH[0]+CH[2],3]
charlie=ch[:, :490].copy()               # sem o 's
o1=np.zeros((CH[3],CH[2]),np.float32); place(o1,charlie,(CH[2]-490)//2,0)
o2=word([(C,0),(U,0),(Lt,-4),(P,-4),(A,-6),(D,0),(O,0)],GU[2],GU[3])
for (cx,cy,cw,chh),o in ((CH,o1),(GU,o2)):
    out[cy:cy+chh,cx:cx+cw,3]=o; out[cy:cy+chh,cx:cx+cw,:3]=255
Image.fromarray(out.clip(0,255).astype(np.uint8),'RGBA').save(B+'blood/gfx_mapblood_pt.png')
def prev(img,box):
    x,y,w,h=box; c=img[y:y+h,x:x+w]; a=c[:,:,3:4]/255; v=c[:,:,:3]*a+np.array([40,40,40])*(1-a); return v
pv=np.concatenate([np.concatenate([prev(src,CH),prev(out,CH)],1), np.concatenate([np.pad(prev(src,GU),((0,0),(0,125),(0,0))),np.pad(prev(out,GU),((0,0),(0,125),(0,0)))],1)],0)
Image.fromarray(pv.clip(0,255).astype(np.uint8)).save(B+'blood/lado_a_lado.png'); print('ok')
