"""Copia do jogo instalado (versão Steam, SEM a tradução) os 5 arquivos que a tradução troca para backup/.
Uso: python scripts/copia_originais.py "C:/Program Files (x86)/Steam/steamapps/common/Charlie Murder"
Confere cada arquivo pela assinatura (SHA-1) guardada no instalador (instalador/CharlieMurder_PTBR.iss).
Se não bater, o jogo foi atualizado pela Steam (ou ainda está com a tradução instalada): o script avisa."""
import hashlib, os, re, shutil, sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(R, 'scripts'))
from arquivos import ARQS

if len(sys.argv) < 2:
    raise SystemExit(__doc__)
J = sys.argv[1]
if not os.path.isfile(os.path.join(J, 'CharlieMurder.exe')):
    raise SystemExit(f'Não achei o CharlieMurder.exe em {J}')
iss = open(os.path.join(R, 'instalador', 'CharlieMurder_PTBR.iss'), encoding='utf-8-sig').read()
sha = lambda p: hashlib.sha1(open(p, 'rb').read()).hexdigest()
ruim = 0
for a in ARQS:
    w = a.replace('/', '\\')
    so, sp = re.search(r"Lista\[\d+\] := '" + re.escape(w) + r"'; ShaO\[\d+\] := '([0-9a-f]+)'; ShaP\[\d+\] := '([0-9a-f]+)'", iss).groups()
    h = sha(os.path.join(J, a))
    if h == sp:
        raise SystemExit(f'O {a} do jogo está com a tradução instalada. Desinstale a tradução '
                         '(ou use "Verificar integridade dos arquivos" na Steam) e rode de novo.')
    os.makedirs(os.path.dirname(os.path.join(R, 'backup', a)), exist_ok=True)
    shutil.copyfile(os.path.join(J, a), os.path.join(R, 'backup', a))
    if h != so:
        print(f'ATENÇÃO: {a} é diferente da versão da tradução (o jogo foi atualizado?)'); ruim += 1
    else:
        print(f'{a}: copiado, assinatura confere')
sys.exit(1 if ruim else 0)
