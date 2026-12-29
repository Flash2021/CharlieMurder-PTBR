import sys; sys.path.insert(0,'scripts/fim')
import numpy as np
from PIL import Image
from hand import *
src=Src(np.asarray(Image.open('analise/fim/p13.png').convert('RGB')).astype(float),225,25,110)
xs=[(297,318),(314,336),(336,379),(378,394),(394,407),(407,423),(424,451),(450,468),(467,483),(484,501),(502,512)]
sheet([src.glyph(a,b,95,170) for a,b in xs],'analise/fim/look13b.png',3)
xs=[(322,343),(346,368),(370,392),(393,415),(413,433),(428,452),(452,474)]
sheet([src.glyph(a,b,30,95) for a,b in xs],'analise/fim/look13c.png',3)
