# Charlie Murder — Tradução PT-BR

**Tradução PT-BR: Flash21** · versão 1.0 · para a versão Steam do jogo

## Baixar

👉 **[Baixe o instalador na página de Releases](https://github.com/Flash2021/CharlieMurder-PTBR/releases/latest)** (`CharlieMurder_Traducao_PTBR_v1.0.exe`).

1. Feche o jogo.
2. Execute o instalador. Ele encontra o jogo sozinho (ou selecione o `CharlieMurder.exe` na pasta do jogo).
3. Abra o jogo pela Steam. Com o Windows em português, ele já abre em português. Com o Windows em outro idioma: na Steam, clique com o botão direito no jogo > **Propriedades** > **Opções de inicialização** e escreva `-lang pt`.

Se a Steam restaurar os arquivos do jogo, é só executar o instalador de novo. Para remover, desinstale pelo Windows (Configurações > Aplicativos). Mais detalhes no [LEIAME](instalador/LEIAME.txt).

## Sobre a tradução

Tradução completa para português do Brasil, feita a partir do **inglês**, o idioma original do jogo, sem cortes nem censura: os palavrões e a violência continuam lá. Ela substitui o português antigo que vinha com o jogo.

- Falas da história e dos personagens, e-mails e os posts dos fãs no Squ.iddl.us (inclusive os que ficavam presos no executável)
- Itens, roupas, armas, habilidades, tatuagens, lojas, mapa, menus, opções, controles, tutoriais e conquistas
- Imagens com texto, refeitas com as letras do próprio jogo: as faixas das lutas (LIBERADO, BORA?, BRIGA!, OBLITERADOS!), a pichação CHARLIE / CULPADO nas paredes das fases e os painéis do final

Continuam no original: o logotipo, os créditos, as placas e cartazes do cenário e o que a Steam mostra fora do jogo. As imagens traduzidas não têm versão por idioma: aparecem em português em qualquer idioma do jogo.

| Faixas | Pichação |
|---|---|
| <img src="docs/comparacoes/faixas.png" width="400"> | <img src="docs/comparacoes/pichacao.png" width="400"> |

Painéis do final (original × português): [docs/comparacoes/paineis_do_final.png](docs/comparacoes/paineis_do_final.png)

## Apoie o tradutor

A tradução é **gratuita**. Se ela te ajudou e você quiser apoiar o trabalho (totalmente opcional):

**LivePix: https://livepix.gg/flash21**

<img src="apoio_livepix.png" alt="QR code do LivePix de Flash21" width="220">

## O que tem neste repositório

Tudo o que é preciso para refazer ou corrigir a tradução, menos os arquivos do jogo (é só ter o jogo instalado pela Steam).

| Pasta | Conteúdo |
|---|---|
| `texto/` | `pt.txt` (tradução, `chave=valor`, `\n` literal = quebra de linha), `en.txt` (texto original do jogo), `hard.tsv` (os 127 textos que ficavam fixos no executável, com inglês e português) e o glossário com a ficha dos personagens |
| `traducao/` | A mesma tradução numa tabela só para leitura (`pt.tsv`: chave, inglês, português) e o glossário |
| `imagens/` | As 3 texturas com texto em PNG: `original_en/` e `pt/` |
| `scripts/` | Montagem (`montar.py`), conferência (`checar.py`), cópia dos originais, instalador e teste; os scripts que fizeram as imagens (`banners.py`, `mapblood.py`, `fim/`) e o código-fonte das ferramentas em C# |
| `ferramentas/` | `cmtool.exe` (textos do exe e satélite pt), `xnbtex.exe` (lê as texturas pelo FNA), `dump_il.exe` (listagem IL do exe) e `dnlib.dll` (MIT) |
| `docs/` | Notas técnicas, comparações das imagens e, em `steam/`, o texto e a capa do guia da Steam |
| `instalador/` | Script do Inno Setup, modelo, LEIAME e imagens do instalador |

Encontrou um erro? Abra uma *issue* dizendo onde aparece e como está.

## Como refazer a tradução a partir daqui

Requer Windows, Python 3.12 (`pip install -r requirements.txt`), Inno Setup 6 e o jogo instalado pela Steam **sem** a tradução.

1. `python scripts/copia_originais.py "C:/Program Files (x86)/Steam/steamapps/common/Charlie Murder"` — copia os 5 arquivos originais para `backup/` e confere a assinatura. Se a Steam tiver atualizado o jogo, ele avisa.
2. Corrija o que precisar em `texto/pt.txt` (ou `texto/hard.tsv`, última coluna) e rode `python scripts/checar.py` (chaves, códigos `[...]`, quebras de linha, formas de Portugal).
3. Imagens: edite os scripts e rode-os (veja `docs/notas_tecnicas.md`); copie o resultado para `imagens/pt/`.
4. `python scripts/montar.py` — gera `saida/` (exe, satélite pt e as 3 texturas).
5. `python scripts/monta_instalador.py` (com `--versao 1.1` para mudar a versão) — atualiza as assinaturas no `.iss` e o LEIAME e copia os arquivos para `instalador/arquivos/`.
6. Compile `instalador/CharlieMurder_PTBR.iss` no Inno Setup 6 (`ISCC.exe`); o instalador sai em `instalador/saida/`. Para testar numa cópia do jogo, compile também com `/DTeste` e rode `scripts/testa.sh` (Git Bash).

Para voltar ao original, desinstale ou use "Verificar integridade dos arquivos" na Steam.

## Aviso

Tradução feita por fã, gratuita e sem vínculo com os autores do jogo.
Charlie Murder é um jogo da Ska Studios; os direitos do jogo, dos textos e das imagens originais pertencem a eles.
Este repositório não contém o jogo: é preciso ter a versão Steam original.
