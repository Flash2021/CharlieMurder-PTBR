# png2xnb.py entrada.png saida.xnb : Texture2D XNA 4 (SurfaceFormat.Color, 1 nivel, sem compressao), RGBA cru como no dump
import sys, struct
from PIL import Image
im=Image.open(sys.argv[1]).convert('RGBA'); w,h=im.size; px=im.tobytes()
def s7(n):
    o=b''
    while True:
        b=n&0x7f; n>>=7
        if n: o+=bytes([b|0x80])
        else: return o+bytes([b])
rn=b'Microsoft.Xna.Framework.Content.Texture2DReader, Microsoft.Xna.Framework.Graphics, Version=4.0.0.0, Culture=neutral, PublicKeyToken=842cf8be1de50553'
body=s7(1)+s7(len(rn))+rn+struct.pack('<i',0)+s7(0)+s7(1)+struct.pack('<iIII',0,w,h,1)+struct.pack('<I',len(px))+px
flags=int(sys.argv[3],0) if len(sys.argv)>3 else 0
hdr=b'XNBw'+bytes([5,flags])
open(sys.argv[2],'wb').write(hdr+struct.pack('<I',6+4+len(body))+body)
print(sys.argv[2], w, h, 6+4+len(body))
