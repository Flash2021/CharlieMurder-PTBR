# Charlie Murder (Steam) — notas técnicas da tradução

## Motor e idioma
- FNA / .NET Framework 4 (`CharlieMurder.exe` + `FNA.dll`, SDL3, FAudio).
- Texto: recurso `CharlieWin.CharlieText.resources` dentro do exe (inglês, neutro) e satélites
  `<cultura>\CharlieMurder.resources.dll` (de, es, fr, it, ja, pt, ru). O jogo já trazia um `pt` antigo (fraco);
  a tradução **substitui esse satélite**.
- O idioma vem de `CultureInfo.CurrentUICulture` (Windows pt-BR/pt-PT → satélite `pt`). `Program.Main` aceita
  `-lang <cultura>` (`new CultureInfo(arg)` → `CharlieText.Culture`): `-lang pt` força o português.
- Os valores do recurso guardam `\n` **literal** (barra + n); não converter.
- A fonte `gfx/text` já tem todos os acentos do português.

## Textos fixos no exe (`texto/hard.tsv`)
- Posts dos fãs no Squ.iddl.us (`Phraser`/`SquiddleCatalog`), 3 e-mails (luvas, espaços de inventário),
  ": ON/OFF" e telas de demo estavam em `ldstr` no código.
- `scripts/gerar_hard.py` lista esses ldstr → `texto/hard.tsv` (método, ordem, chave hc_000..126, inglês, PT).
  Ele lê `dump/il_all.txt`, gerado por `ferramentas/dump_il.exe <exe original> dump/il_all.txt` (fonte em
  `scripts/dump_il.cs`; grava em cp850 como o console, então ɋ e aspas curvas viram ? e aspas retas).
- `ferramentas/cmtool.exe hc` troca cada ldstr por `CharlieText.Get("hc_NNN")` e grava o inglês no recurso neutro
  (o jogo em inglês continua igual); `cmtool sat` gera o satélite pt com `texto/pt.txt` + as chaves hc.
- O e-mail das luvas tem o glifo U+024B (ícone de raio na fonte do jogo): tem de ficar.
- `cmtool` usa dnlib (incluída em `ferramentas/`, licença MIT). Fonte: `scripts/cmtool.cs`
  (compilar: `csc -r:dnlib.dll cmtool.cs`).

## Texturas (.xnb)
- `Content/gfx/*.xnb`, Texture2D XNA 4. As traduzidas são regravadas como SurfaceFormat.Color, 1 nível, sem
  compressão (`scripts/png2xnb.py in.png out.xnb 0x01`), por isso ficam maiores (credits_good: 1,3 → 15,7 MB).
- `ferramentas/xnbtex.exe dump <Content> <saida> gfx/nome` lê pelo próprio FNA e grava PNG RGBA exato (precisa do
  `FNA.dll`/`FNA3D.dll` do jogo ao lado). Usado para extrair os originais e conferir os traduzidos recarregando.
- `gfx/master.zcm` = tabela de células (recortes) de cada textura (`scripts/zcmdump.cs`).
- Mapas: `map/data/*.zax` = [nome da textura com prefixo de tamanho][0x01][int32 célula][5 floats] por peça.
  `gfx/text` e `gfx/credits_good` não aparecem em nenhum mapa; `gfx/mapblood` aparece em 25 mapas, mas as células
  traduzidas (11 = "CHARLIE'S", 12 = "GUILTY") só em burnedlot (11 e 12), construction5, mall2, mall3 e mall4x (11).
  As manchas de sangue (células 0–10) ficaram iguais.
- As texturas não têm versão por idioma: aparecem em português em qualquer idioma.

### Como as imagens foram feitas
Sempre com as **letras do próprio original** (nenhuma fonte de computador):
- `scripts/banners.py`: faixas de `gfx/text` (LIBERADO / BORA? / BRIGA! / OBLITERADOS!); o "S" saiu do gancho do "?".
- `scripts/mapblood.py`: pichação CHARLIE / CULPADO.
- `scripts/fim/`: painéis do final (`credits_good` = 4 colunas x 5 linhas de 512x384; painel = linha*4+coluna;
  com texto: 5, 7, 9, 13, 19; `credits_bad` não tem texto).
  - `recorta.py` → `analise/fim/pXX.png`; `buildXX.py` → `pXX_pt.png`; `montar_creditos.py` cola só os pixels
    alterados na textura (alfa original preservado) → `analise/fim/gfx_credits_good_pt.png`.
  - `rect.py` (classe `Band`): retifica faixas em perspectiva/curvas (topo/base por função, escala horizontal
    (H/h)^p) e desfaz depois. `glyph.py`/`hand.py`: recorte de letras por componentes conexos ou fatias de coluna.
  - Letras que faltavam foram montadas de pedaços de outras (ex.: D = haste do I + metade do O; Ç com cedilha do
    S; til dos arcos do O). Texto antigo apagado com `cv2.inpaint` (Telea/NS), máscara sem o contorno escuro.
- Depois de rodar, copiar os resultados para `imagens/pt/` (gfx_text.png, gfx_mapblood.png, gfx_credits_good.png).
  Os scripts refazem byte a byte as imagens publicadas a partir de `imagens/original_en/`.

## Coisas que NÃO precisam de tradução
- Texturas sobra do Xbox, não carregadas no PC: menu, select, roster, bubbles, seal, comic, board, letters.
- A pichação do passeio de barco (castleride) é legendada pelo próprio jogo (boat_1..5).
- Não há vídeos.

## Teste
- Sem abrir o jogo: `scripts/teste_textos.cs` (gera posts do Squ.iddl.us) e `scripts/medir.cs`
  (largura pela tabela Text.GetLength do jogo) rodando numa cópia.
- `scripts/checar.py`: chaves, códigos `[x]`, `\n`/`\r`, formas de Portugal.
- No jogo: abre direto pelo exe (com `steam_appid.txt`). Teclas só para a janela do jogo (PostMessage), nunca
  entrada global. Teclado: espaço = pular/aceitar, U/O = ataques, WASD = andar, Esc = inventário, Enter = pausa.
- Instalador: `scripts/testa.sh` (cópia falsa do jogo em `teste_inst/`) e `scripts/telas.ps1` (fotos das telas).
