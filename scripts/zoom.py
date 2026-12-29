# zoom.py img x0 x1 out [S] : recorte ampliado com grade de 5px (linhas fortes a cada 10)
import sys
from PIL import Image, ImageDraw
im=Image.open(sys.argv[1]).convert('RGBA'); x0,x1=int(sys.argv[2]),int(sys.argv[3]); S=int(sys.argv[5]) if len(sys.argv)>5 else 4
h=im.size[1]; c=im.crop((x0,0,x1,h)).resize(((x1-x0)*S,h*S),Image.NEAREST)
bg=Image.new('RGBA',c.size,(70,40,40,255)); bg.alpha_composite(c); d=ImageDraw.Draw(bg)
G=int(sys.argv[6]) if len(sys.argv)>6 else 5
for x in range(x0-x0%G,x1,G):
    X=(x-x0)*S; d.line([(X,0),(X,bg.size[1])],fill=(0,255,255,200) if x%(2*G)==0 else (255,255,0,70))
    if x%(2*G)==0: d.text((X+2,2),str(x),fill=(0,255,255,255))
for y in range(0,h,G):
    d.line([(0,y*S),(bg.size[0],y*S)],fill=(0,255,0,170) if y%(2*G)==0 else (255,255,0,60))
    if y%(2*G)==0: d.text((2,y*S+1),str(y),fill=(0,255,0,255))
bg.convert('RGB').save(sys.argv[4])
