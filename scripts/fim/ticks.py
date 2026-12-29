# ticks.py in.png S out : marca a cada 10 px (escala S)
import sys
from PIL import Image, ImageDraw
im=Image.open(sys.argv[1]).convert('RGB'); S=int(sys.argv[2])
c=Image.new('RGB',(im.size[0],im.size[1]+14),(255,255,255)); c.paste(im,(0,14)); d=ImageDraw.Draw(c)
for x in range(0,im.size[0]//S,5):
    X=x*S; d.line([(X,14 if x%10 else 0),(X,c.size[1])],fill=(255,0,0) if x%10==0 else (255,180,180))
    if x%10==0: d.text((X+1,0),str(x),fill=(255,0,0))
c.save(sys.argv[3])
