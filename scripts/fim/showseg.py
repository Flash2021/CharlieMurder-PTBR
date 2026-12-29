# showseg.py strip.png x0 S "a-b,c-d,..." out
import sys
from PIL import Image, ImageDraw
im=Image.open(sys.argv[1]).convert('RGB'); x0=int(sys.argv[2]); S=int(sys.argv[3])
d=ImageDraw.Draw(im)
for i,p in enumerate(sys.argv[4].split(',')):
    a,b=map(int,p.split('-'))
    d.rectangle([(a-x0)*S,0,(b-x0)*S-1,im.size[1]-1],outline=(255,0,0) if i%2 else (0,0,255))
    d.text(((a-x0)*S+2,im.size[1]-12),str(i),fill=(255,0,0))
im.save(sys.argv[5])
