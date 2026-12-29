import sys; sys.path.insert(0,'scripts/fim')
import numpy as np
from PIL import Image
from hand import *
src=Src(np.asarray(Image.open('analise/fim/p13.png').convert('RGB')).astype(float),225,25,110)
G=src.glyph(350,381,245,300); S=src.glyph(308,344,170,245); B=src.glyph(378,394,95,170); P=src.glyph(378,397,170,245); O=src.glyph(429,451,170,245); A=src.glyph(413,433,30,95); E=src.glyph(314,336,95,170); V=src.glyph(322,343,30,95)
sheet([G,S,B,P,O,A,E,V],'analise/fim/look13.png')
