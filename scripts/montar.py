"""Monta saida/ a partir de backup/ (originais, via copia_originais.py), texto/ e imagens/pt/.
  CharlieMurder.exe              <- ferramentas/cmtool.exe hc  (textos fixos do exe -> recurso; inglês igual)
  pt/CharlieMurder.resources.dll <- ferramentas/cmtool.exe sat (texto/pt.txt + texto/hard.tsv)
  Content/gfx/*.xnb              <- scripts/png2xnb.py (imagens/pt/*.png, Color sem compressão)
Uso: python scripts/montar.py"""
import os, subprocess, sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(R)
sys.path.insert(0, 'scripts')
from arquivos import ARQS, TEX

for a in ARQS:
    if not os.path.isfile('backup/' + a):
        raise SystemExit(f'falta backup/{a}: rode antes scripts/copia_originais.py "<pasta do jogo>"')
os.makedirs('saida/pt', exist_ok=True); os.makedirs('saida/Content/gfx', exist_ok=True)
run = lambda *c: subprocess.run(c, check=True, stdout=subprocess.DEVNULL)
run(os.path.abspath('ferramentas/cmtool.exe'), 'hc', 'backup/CharlieMurder.exe', 'texto/hard.tsv', 'saida/CharlieMurder.exe')
run(os.path.abspath('ferramentas/cmtool.exe'), 'sat', 'backup/pt/CharlieMurder.resources.dll', 'texto/pt.txt', 'texto/hard.tsv',
    'saida/pt/CharlieMurder.resources.dll')
for a, png in TEX.items():
    run(sys.executable, 'scripts/png2xnb.py', 'imagens/pt/' + png, 'saida/' + a, '0x01')
subprocess.run([sys.executable, 'scripts/checar.py'], check=True)
print('saida/ montada:', len(ARQS), 'arquivos')
