"""Imagens do instalador com a arte do próprio jogo (arte e logo da biblioteca da Steam, app 405290):
logo em cima sobre o fundo vermelho desfocado, a banda embaixo. icone.ico e creditos.bmp são os de todos os projetos.
uso: python scripts/imagens_instalador.py ["pasta da Steam"]  (padrão: C:/Program Files (x86)/Steam)
as imagens prontas já estão em instalador/imagens/; só precisa rodar para refazê-las"""
import os, sys
from PIL import Image, ImageFilter
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
L = os.path.join(sys.argv[1] if len(sys.argv) > 1 else 'C:/Program Files (x86)/Steam', 'appcache', 'librarycache', '405290') + '/'
h = Image.open(L + 'library_hero.jpg').convert('RGB')
logo = Image.open(L + 'logo.png').convert('RGBA')
W, H = 410, 785
can = h.crop((60, 0, 460, 620)).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(8))
cena = h.crop((1010, 0, 1910, 620)).resize((W, round(620 * W / 900)), Image.LANCZOS)
m = Image.linear_gradient('L').resize(cena.size).point(lambda v: min(255, v * 4))
can.paste(cena, (0, H - cena.height), m)
bb = logo.getbbox(); lg = logo.crop(bb)
lw = 380; lg = lg.resize((lw, round(lg.height * lw / lg.width)), Image.LANCZOS)
sombra = Image.new('RGBA', lg.size, (0, 0, 0, 0)); sombra.putalpha(lg.getchannel('A').filter(ImageFilter.GaussianBlur(6)))
can.paste(sombra, ((W - lw) // 2 + 3, 93), sombra); can.paste(lg, ((W - lw) // 2, 90), lg)
can.save('instalador/imagens/wizard.bmp')
h.crop((1320, 120, 1580, 380)).resize((138, 138), Image.LANCZOS).save('instalador/imagens/wizard_pequena.bmp')
print('ok')
