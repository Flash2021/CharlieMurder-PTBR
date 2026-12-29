# recorta os 5 painéis com texto de imagens/original_en/gfx_credits_good.png para analise/fim/pXX.png (entrada dos buildXX.py)
# textura 2048x1920 = 4 colunas x 5 linhas de 512x384; painel = linha*4 + coluna. Rodar da raiz do projeto.
import os
from PIL import Image
os.makedirs('analise/fim', exist_ok=True)
o = Image.open('imagens/original_en/gfx_credits_good.png').convert('RGBA')
for i in (5, 7, 9, 13, 19):
    r, c = divmod(i, 4)
    cr = o.crop((c * 512, r * 384, c * 512 + 512, r * 384 + 384))
    if i == 13:
        p = cr.convert('RGB')                      # o 13 foi recortado sem fundo
    else:
        p = Image.new('RGBA', cr.size, (0, 0, 0, 255)); p.alpha_composite(cr); p = p.convert('RGB')
    p.save('analise/fim/p%02d.png' % i)
print('ok')
