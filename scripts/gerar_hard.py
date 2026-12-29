"""Gera texto/hard.tsv: metodo, ocorrencia, chave, ingles, portugues (\\n = quebra real)."""
import os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = open(os.path.join(R, 'dump', 'il_all.txt'), encoding='utf-8', errors='replace').read().split('\n')
SQ = 'CharlieWin.player.squiddlus.'
PH = {  # [chave]: lista PT na mesma ordem/quantidade do original (None = manter)
 '[awesome]': ['animal', 'foda', 'da hora', 'massa', 'incrível', 'de arrepiar', 'do caralho', 'F0DA', 'incrível pra caralho'],
 '[awful]': ['terrível', 'horrível', 'HORRÍVEL'],
 '[loved]': ['amei', 'pirei com'],
 '[album]': None, '[song]': None, '[name]': None,
 '[flipout]': ['piro', 'enlouqueço', 'quebro tudo'],
 '[beatup]': ['espancar', 'descer o cacete em', 'nocautear', 'matar', 'meter a porrada em'],
 '[beatingup]': ['espancando', 'descendo o cacete em', 'MATANDO', 'metendo a porrada em'],
 '[boss]': ['um chefão'],
 '[rock]': ['detona', 'manda bem', 'DETONA', 'EXPLODE MEU MUNDO'],
 '[you]': ['você', 'vc'],
 '[your]': ['seu', 'seu'],
 '[youre]': ['vc é', 'você é', 'você é', 'cê é', 'vc e', 'vc eh'],
 '[love]': ['amo', 'AMO', 'tô de QUATRO pelo', 'piro no', 'surto com o'],
 '[stuffmusic]': ['som', 'trampo', 'som foda', 'som FODA'],
 '[hi]': ['oi', 'OI', 'EI', 'ei', 'OIE', 'eae', 'OPA', 'opa'],
 '[timeago]': ['ontem à noite', 'semana passada', 'outro dia', 'umas duas semanas atrás'],
 '[exclaim]': [None, None, None, None, '! KKKKK!', None, None],
 '[vocals]': ['vocal', 'gogó', 'canto'],
 '[guitar]': ['riff', 'solo'],
 '[bass]': ['baixo'],
 '[drums]': ['batuque', 'som de bateria'],
 '[baddy]': ['caras maus', 'zumbis', 'zumbis ou sei lá o quê', 'bandidos', 'zumbis fodões', 'bichos assustadores', 'zumbis assustadores pra caralho'],
}
TP = {
 "[name] been listening to [you] guys lately... [awesome] stuff[exclaim]": "[name] tô ouvindo [you]s direto ultimamente... som [awesome][exclaim]",
 "[name] sometimes i put on [album] and [flipout][exclaim]": "[name] às vezes eu ponho o [album] e [flipout][exclaim]",
 "[name] still can't believe how [awesome] [song] is": "[name] ainda não acredito no quanto [song] é [awesome]",
 "[name] [awesome] show [timeago][exclaim]": "[name] show [awesome] [timeago][exclaim]",
 "[name] I just saw [you] [beatingup] [baddy]": "[name] acabei de ver [you] [beatingup] [baddy]",
 "[name] watch out for those [baddy][exclaim]": "[name] cuidado com esses [baddy][exclaim]",
 "[name] [beatup] some [baddy] for me[exclaim]": "[name] vai lá [beatup] uns [baddy] por mim[exclaim]",
 "Watching [name] [beatup] some [baddy][exclaim]": "Vendo [name] [beatup] uns [baddy][exclaim]",
 "Guess who just [beatup] [boss]? [name], that's who[exclaim]": "Adivinha quem acabou de [beatup] [boss]? [name], é claro[exclaim]",
 "Looking out my window... [name] is [beatingup] [boss][exclaim]": "Olhando pela janela... [name] tá [beatingup] [boss][exclaim]",
 "[name] [hi]! [love] [your] [stuffmusic][exclaim]": "[name] [hi]! [love] [your] [stuffmusic][exclaim]",
 "Following [name]. [you] should too[exclaim]": "Seguindo [name]. [you] devia seguir também[exclaim]",
 "[name] [hi]. Saw [you] [timeago] and figured a follow was in order[exclaim]": "[name] [hi]. Vi [you] [timeago] e achei que valia um follow[exclaim]",
 "Just started following [name]": "Comecei a seguir [name]",
 "[name] [youre] a [awesome] singer[exclaim]": "[name] [youre] [awesome] no vocal[exclaim]",
 "[name] [awesome] [vocals] on [song][exclaim]": "[name] [vocals] [awesome] em [song][exclaim]",
 "[name] [youre] a [awesome] guitarist[exclaim]": "[name] [youre] [awesome] na guitarra[exclaim]",
 "[name] [awesome] [guitar] on [song][exclaim]": "[name] [guitar] [awesome] em [song][exclaim]",
 "[name] [youre] a [awesome] bassist[exclaim]": "[name] [youre] [awesome] no baixo[exclaim]",
 "[name] [awesome] [bass] on [song][exclaim]": "[name] [bass] [awesome] em [song][exclaim]",
 "[name] [youre] a [awesome] drummer[exclaim]": "[name] [youre] [awesome] na bateria[exclaim]",
 "[name] [awesome] [drums] on [song][exclaim]": "[name] [drums] [awesome] em [song][exclaim]",
 "[name] [youre] hot[exclaim]": "[name] [youre] um tesão[exclaim]",
}
OUTROS = {
 'Thunder Gloves!': 'Luvas de Raio!',
 'Found a pair of gloves with a ? icon? Sounds dangerous to wear on your body, right?\\nWrong!!\\nYou\'ve got some shock-infused mitts there, and anyone you hit might just get zapped!\\n':
   'Achou um par de luvas com um ícone \u024b? Parece perigoso vestir isso no corpo, né?\\nErrado!!\\nVocê arrumou umas luvas cheias de choque, e qualquer um que você bater pode levar uma descarga!\\n',
 'New Inventory Slots!': 'Novos Espaços no Inventário!',
 '5 extra inventory slots are ready! Time to do some looting, am I right?\\n': '5 espaços extras no inventário prontos! Hora de saquear um pouco, né não?\\n',
 "You've got 60 inventory slots! Hoard! Hoard!\\n": 'Você tem 60 espaços no inventário! Acumule! Acumule!\\n',
 ': OFF': ': DESL.', ': ON': ': LIG.',
 'Thanks for playing!': 'Valeu por jogar!', "We're getting there...": 'Estamos chegando lá...',
 'Punk rock apocalypse': 'O apocalipse punk rock', 'comes soon to XBLA.': 'chega logo à XBLA.',
 'Punk rock post-apocalypse in 2012!': 'Pós-apocalipse punk rock em 2012!',
 'I love you Michelle!': 'Eu te amo, Michelle!', 'Thanks for making me': 'Obrigado por me fazer',
 'the happiest guy ever!': 'o cara mais feliz do mundo!',
}
MET = {SQ + 'Phraser::Init', SQ + 'SquiddleCatalog::Init', SQ + 'EmailBank::Init', 'CharlieWin.menu.levels.Settings::.ctor'} | \
      {'CharlieWin.map.specialModes.mode.%s::Init' % x for x in 'Brooms ChurchKiller CirceMode HotelSmash TrialEnd DemoEnd MashupMode'.split()}
out = []; m = None; cnt = {}; chave = None; idx = 0
for i, l in enumerate(L):
    if l.startswith('== '):
        m = l[3:]; cnt = {}; chave = None; continue
    if m not in MET or ': ldstr "' not in l: continue
    s = re.search(r'ldstr "(.*)"$', l).group(1)
    n = cnt.get(s, 0); cnt[s] = n + 1
    pt = None
    if m.endswith('Phraser::Init'):
        if 'newarr' in L[i + 2]: chave = s; idx = 0; continue
        lst = PH[chave]
        if lst is not None: pt = lst[idx]
        idx += 1
    elif m.endswith('SquiddleCatalog::Init'):
        pt = TP.get(s)
    else:
        pt = OUTROS.get(s)
    if pt is not None and pt != s:
        assert pt.count('\u024b') == ('Found a pair' in s)
        out.append((m, n, 'hc_%03d' % len(out), s, pt))
with open(os.path.join(R, 'texto', 'hard.tsv'), 'w', encoding='utf-8', newline='\n') as f:
    for a in out: f.write('%s\t%d\t%s\t%s\t%s\n' % a)
print(len(out), 'trocas')
for k, v in PH.items():
    pass
