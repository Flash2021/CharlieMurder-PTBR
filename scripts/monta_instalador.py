"""Gera instalador/CharlieMurder_PTBR.iss (modelo comum dos instaladores Flash21, com lista de arquivos e SHA-1) e o LEIAME;
copia os 5 arquivos de saida/ para instalador/arquivos/.
Compilar: ISCC.exe CharlieMurder_PTBR.iss  (e /DTeste para o teste em cópia).  Opção: --versao X.Y"""
import hashlib, os, re, shutil, argparse, sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(R)
sys.path.insert(0, 'scripts')
from arquivos import ARQS
_ap = argparse.ArgumentParser(); _ap.add_argument('--versao', default='1.0'); VERSAO = _ap.parse_args().versao
sha = lambda p: hashlib.sha1(open(p, 'rb').read()).hexdigest()

if os.path.isdir('instalador/arquivos'): shutil.rmtree('instalador/arquivos')
lista = []
for a in ARQS:
    os.makedirs(os.path.dirname('instalador/arquivos/' + a), exist_ok=True)
    shutil.copyfile('saida/' + a, 'instalador/arquivos/' + a)
    lista.append((a.replace('/', '\\'), sha('backup/' + a), sha('saida/' + a)))
    assert lista[-1][1] != lista[-1][2], a

s = open('instalador/modelo/modelo_base.iss', encoding='utf-8-sig').read()
s = s.replace('#define AppVer "1.0"', f'#define AppVer "{VERSAO}"')


def t(a, b):
    global s
    assert a in s, a
    s = s.replace(a, b)


def corta(a, b, novo=''):
    global s
    i = s.index(a); j = s.index(b, i)
    s = s[:i] + novo + s[j:]


corta('; Instalador da', '\n#define AppVer', """; Instalador da tradução PT-BR de Charlie Murder (Steam)
; Compilar: ISCC.exe CharlieMurder_PTBR.iss   (antes: scripts\\montar.py e scripts\\monta_instalador.py)
; Troca 5 arquivos: CharlieMurder.exe (textos fixos passam a vir do recurso), pt\\CharlieMurder.resources.dll
; (todo o texto PT-BR) e 3 texturas em Content\\gfx (faixas, pichação, painéis do final).
; Originais em PTBR_Traducao\\original. Desinstalar devolve os originais.
""")
t('"Scarygirl-PTBR"', '"CharlieMurder-PTBR"')
t('5C6A2F31-0000-4B8E-9D27-202370A1B0AA', '53B9EC45-0000-4C9B-A1EC-6D13F43130AA')
t('5C6A2F31-8E41-4B8E-9D27-202370A1B062', '53B9EC45-6370-4C9B-A1EC-6D13F4313614')
t('Scarygirl_Traducao', 'CharlieMurder_Traducao')
FIM = ('É só abrir o jogo pela Steam. Com o Windows em português, o jogo já abre em português.%n%n'
       'Windows em outro idioma: na Steam, clique com o botão direito no jogo > Propriedades > '
       'Opções de inicialização e escreva: -lang pt%n%n'
       'O jogo salvo e as conquistas da Steam não são afetados. Se a Steam restaurar os arquivos, execute este instalador de novo.')
corta('WelcomeLabel2=', 'BeveledLabel=', f"""WelcomeLabel2=Este assistente vai instalar em Charlie Murder (versão Steam) a tradução para português do Brasil, feita a partir do inglês, o idioma original do jogo. Ela substitui o português antigo que vinha com o jogo.%n%nTextos: falas, e-mails, posts dos fãs no Squ.iddl.us, itens, habilidades, menus, tutoriais e conquistas, além das faixas das lutas (LIBERADO, BRIGA!, OBLITERADOS!...), da pichação CHARLIE / CULPADO e dos painéis do final.%n%nFeche o jogo antes de continuar.
FinishedHeadingLabel=Tradução instalada!
FinishedLabel={FIM}
FinishedLabelNoIcons={FIM}
""")
linhas = ''.join(f"  Lista[{i}] := '{a}'; ShaO[{i}] := '{o}'; ShaP[{i}] := '{p}';\n" for i, (a, o, p) in enumerate(lista))
corta('procedure InitLista;', 'function JogoEm(Dir: String): Boolean;', f"""procedure InitLista;
begin
  if GetArrayLength(Lista) > 0 then exit;
  SetArrayLength(Lista, {len(lista)}); SetArrayLength(ShaO, {len(lista)}); SetArrayLength(ShaP, {len(lista)});
{linhas}end;

""")
corta('  GAMEDIR =', '  GUARDA =', "  GAMEDIR = 'Charlie Murder';\n  GAMEEXE = 'CharlieMurder.exe';\n  PASTA = '';\n  GAM = 'Content\\gfx\\text.xnb';\n")
t("DirExists(AddBackslash(Dir) + 'Maps\\eng');", "FileExists(AddBackslash(Dir) + 'FNA.dll');")
t("'Selecione o executável de Scarygirl.'", "'Selecione o executável de Charlie Murder.'")
t("'Scarygirl|'", "'Charlie Murder|'")
t('Não encontrei os arquivos do jogo (pastas Games e Maps) na pasta do executável escolhido.',
  'Não encontrei os arquivos do jogo (FNA.dll e a pasta Content) na pasta do executável escolhido.')
t('Scarygirl', 'Charlie Murder')
assert not re.search(r'Scarygirl|narrador|Games e Maps|\.loc|\.gam', s), \
    re.findall(r'.*(?:Scarygirl|narrador|Games e Maps|\.loc|\.gam).*', s)
open('instalador/CharlieMurder_PTBR.iss', 'w', encoding='utf-8-sig').write(s)

mb = round(sum(os.path.getsize('backup/' + a) for a in ARQS) / 1e6, 1)
open('instalador/LEIAME.txt', 'w', encoding='utf-8-sig').write(f"""CHARLIE MURDER - TRADUÇÃO PT-BR v{VERSAO}
===================================

Tradução PT-BR: Flash21
Apoie o tradutor (opcional): https://livepix.gg/flash21
Arquivos da tradução: https://github.com/Flash2021/CharlieMurder-PTBR

Jogo original: Charlie Murder, da Ska Studios (versão Steam).

O QUE É INSTALADO
Todos os textos do jogo em português: falas da história e dos
personagens, e-mails, os posts dos fãs no Squ.iddl.us, itens, roupas,
armas, habilidades, tatuagens, lojas, mapa, menus, opções, controles,
tutoriais, avisos e conquistas. Também as imagens com texto que fazem
parte da história: as faixas das lutas (LIBERADO, BORA?, BRIGA! e
OBLITERADOS!), a pichação CHARLIE / CULPADO nas paredes das fases e os
painéis do final, refeitos com as letras do próprio jogo.

Esta tradução substitui o português antigo que vinha com o jogo.
Foi feita a partir do inglês, o idioma original, sem cortes nem
suavizações: os palavrões e a violência continuam lá.

Continuam no original: o logotipo, os créditos, as placas e cartazes
do cenário e o que a Steam mostra fora do jogo. As imagens traduzidas
não têm versão por idioma: aparecem em português mesmo se o jogo for
aberto em outro idioma.

O jogo salvo e as conquistas da Steam não são afetados.

COMO ESCOLHER O PORTUGUÊS
O jogo usa o idioma do Windows: com o Windows em português, ele já abre
em português. Com o Windows em outro idioma, na Steam clique com o
botão direito no jogo > Propriedades > Opções de inicialização e
escreva:
   -lang pt

COMO INSTALAR
1. Feche o jogo.
2. Execute o instalador. Ele procura o jogo sozinho; confira o caminho
   do "CharlieMurder.exe" (ou clique em Procurar e selecione o
   executável na pasta do jogo) e clique em Avançar.
3. Abra o jogo pela Steam.

O instalador confere se os arquivos do jogo são da versão esperada
antes de mexer em qualquer coisa. Ele guarda uma cópia dos arquivos
originais (cerca de {mb:.0f} MB) para poder desinstalar.

COMO DESINSTALAR
Painel de Controle > Programas > "Charlie Murder - Tradução PT-BR".
Os arquivos do jogo voltam a ser os originais.

SE A STEAM ATUALIZAR O JOGO
Se a Steam restaurar os arquivos, basta executar o instalador de novo.
Se ele disser que um arquivo não é da versão esperada, o jogo recebeu
uma atualização e a tradução precisa ser ajustada.
""")
print('ok', len(lista), 'arquivo(s)')
