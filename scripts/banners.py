# banners.py : monta as faixas PT (LIBERADO / BORA? / BRIGA! / OBLITERADOS!) com letras recortadas do original gfx/text
import numpy as np
from PIL import Image, ImageDraw
import os; R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace(os.sep,'/')+'/'; B=R+'analise/'; os.makedirs(B+'ban',exist_ok=True); os.makedirs(B+'blood',exist_ok=True)
src=np.array(Image.open(R+'imagens/original_en/gfx_text.png')).astype(np.float32)
ROW={'cleared':320,'ready':448,'fight':576,'oblit':832}
def cut(row,x0,x1,y0=0,y1=128,erase=(),keep=None):
    a=src[ROW[row]+y0:ROW[row]+y1, 512+x0:512+x1].copy()
    m=Image.new('L',(x1-x0,y1-y0),255); d=ImageDraw.Draw(m)
    if keep: m=Image.new('L',(x1-x0,y1-y0),0); d=ImageDraw.Draw(m); d.polygon([(x-x0,y-y0) for x,y in keep],fill=255)
    for poly in erase: d.polygon([(x-x0,y-y0) for x,y in poly],fill=0)
    a[:,:,3]*= (np.array(m,np.float32)/255.0); a[:,:,:3]=255.0
    return a
def scale(a,sx,sy=None):
    sy=sx if sy is None else sy
    h,w=a.shape[:2]; im=Image.fromarray(a[:,:,3].clip(0,255).astype(np.uint8),'L')
    al=np.array(im.resize((max(1,round(w*sx)),max(1,round(h*sy))),Image.LANCZOS)).astype(np.float32)
    o=np.full(al.shape+(4,),255.0,np.float32); o[:,:,3]=al; return o
L={}
# --- letras do OBLITERATED (linha 832)
L['O']=cut('oblit',2,74)
L['B']=cut('oblit',68,113, erase=[[(68,0),(76,0),(76,128),(68,128)]] )
L['L']=cut('oblit',111,147, erase=[[(138,0),(147,0),(147,88),(138,88)]])
L['I']=cut('oblit',136,167, erase=[[(136,88),(147,88),(147,128),(136,128)]])
L['T']=cut('oblit',160,207)
L['ERA']=cut('oblit',203,379, erase=[[(352,20),(379,20),(379,45),(352,45)],[(203,15),(233,15),(233,43),(203,43)]])
L['RA']=cut('oblit',249,379, erase=[[(352,20),(379,20),(379,45),(352,45)]])
L['OBLITERA']=cut('oblit',2,379, erase=[[(352,20),(379,20),(379,45),(352,45)]])
L['D']=cut('oblit',434,477)
L['!']=cut('oblit',476,510)
# --- READY? / FIGHT!
L['?']=cut('ready',395,447)
L['G']=cut('fight',0,0+1)  # preenchido depois
L['R']=scale(cut('ready',96,158),0.85)
L['I2']=scale(cut('fight',172,211),0.85)
L['G']=scale(cut('fight',209,263, erase=[[(209,0),(222,0),(214,30),(209,30)]]),0.85)
L['!2']=scale(cut('fight',398,432),0.85)
L['A']=cut('oblit',288,379, erase=[[(352,20),(379,20),(379,45),(352,45)]])
L['?']=scale(L['?'],0.85)
# --- S feito do gancho do "?" (espelhado em cima, girado 180 embaixo)
hook=cut('ready',395,447,0,96)        # so o gancho, sem o ponto
top=scale(hook[:, ::-1],0.95,0.58)
bot=top[::-1, ::-1]
h1,w1=top.shape[:2]; S=np.zeros((h1*2-14,w1+6,4),np.float32)
S[:h1,6:6+w1]=np.maximum(S[:h1,6:6+w1],top); S[h1-14:h1*2-14,0:w1]=np.maximum(S[h1-14:,0:w1],bot)
pad=np.zeros((128,S.shape[1],4),np.float32); oy=(128-S.shape[0])//2+6; pad[oy:oy+S.shape[0]]=S; L['S']=pad

def word(parts, out_w=500, gap=-4, alvo=None):
    # parts: lista de (chave, dx extra, dy)
    W=sum(L[k].shape[1]+dx+gap for k,dx,dy in parts)+60
    canvas=np.zeros((160,W,4),np.float32); x=30
    for k,dx,dy in parts:
        a=L[k]; h,w=a.shape[:2]; y=16+(128-h)//2+dy+ (128-h)//2*0
        y=16+ (128-h) + dy if h<128 else 16+dy
        canvas[y:y+h,x+dx:x+dx+w]=np.maximum(canvas[y:y+h,x+dx:x+dx+w],a); x+=w+dx+gap
    al=canvas[:,:,3]; ys,xs=np.nonzero(al>8); c=canvas[ys.min():ys.max()+1, xs.min():xs.max()+1]
    h,w=c.shape[:2]; s=min((alvo or out_w)/w, (out_w)/w, 124/h)
    c=scale(c,s) if abs(s-1)>0.01 else c
    h,w=c.shape[:2]; o=np.zeros((128,512,4),np.float32); ox=(512-w)//2; oy=(128-h)//2
    o[oy:oy+h,ox:ox+w]=c; o[:,:,:3]=255.0; return o
WORDS={
 'cleared': [('L',0,0),('I',-2,0),('B',2,0),('ERA',2,0),('D',-6,0),('O',0,0)],
 'ready':   [('B',0,0),('O',2,0),('RA',-2,0),('?',4,0)],
 'fight':   [('B',0,0),('R',2,0),('I2',-4,0),('G',0,0),('A',-6,0),('!2',-2,0)],
 'oblit':   [('OBLITERA',0,0),('D',-6,0),('O',0,0),('S',0,0),('!',0,0)],
}
ALVO={'cleared':406,'ready':343,'fight':332,'oblit':505}
if __name__=='__main__':
    import sys
    out=src.copy()
    prev=[]
    for k,parts in WORDS.items():
        o=word(parts, alvo=ALVO[k]); y=ROW[k]
        out[y:y+128,512:1024]=o
        bg=np.zeros((128,512,4),np.float32); bg[:,:]=(60,40,40,255)
        a=o[:,:,3:4]/255.0; v=o[:,:,:3]*a+bg[:,:,:3]*(1-a)
        prev.append(np.concatenate([v,np.full((128,512,1),255.0)],2))
    Image.fromarray(np.concatenate(prev,0).clip(0,255).astype(np.uint8)).convert('RGB').save(B+'ban/pt_preview.png')
    Image.fromarray(out.clip(0,255).astype(np.uint8),'RGBA').save(B+'ban/gfx_text_pt.png')
    print('ok')
