"""Confere texto/pt.txt contra texto/en.txt: chaves, codigos [x], \\n \\r, PT-PT."""
import os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def ler(p):
    d = {}
    for l in open(p, encoding='utf-8').read().split('\n'):
        if l and not l.startswith('#'):
            k, v = l.split('=', 1)
            if k in d: print('DUPLICADA', k)
            d[k] = v
    return d
en = ler(os.path.join(R, 'texto', 'en.txt')); pt = ler(os.path.join(R, 'texto', 'pt.txt'))
err = 0
for k in pt:
    if k not in en: print('A MAIS', k); err += 1
for k, v in en.items():
    if k not in pt: print('FALTA', k); err += 1; continue
    t = pt[k]
    if sorted(re.findall(r'\[[a-z]+\]', v)) != sorted(re.findall(r'\[[a-z]+\]', t)): print('CODIGOS', k, v, '|', t); err += 1
    for q in ('\\n', '\\r'):
        if v.count(q) != t.count(q): print('QUEBRA', k); err += 1
    if v and not t: print('VAZIO', k); err += 1
    if re.search(r'\b(tu|teu|tua|contigo|vós|vos)\b', t, re.I): print('PT-PT?', k, t)
    if v == t and re.search('[a-z]{3}', v): print('IGUAL', k, v)
print(len(pt), '/', len(en), 'erros:', err)
if err: raise SystemExit(1)
