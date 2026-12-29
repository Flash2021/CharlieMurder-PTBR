# arquivos do jogo que a tradução troca (caminhos relativos à pasta do jogo)
ARQS = [
    'CharlieMurder.exe',                 # textos fixos do executável passam a vir do recurso (cmtool hc)
    'pt/CharlieMurder.resources.dll',    # satélite pt: todo o texto PT-BR (cmtool sat)
    'Content/gfx/text.xnb',              # faixas LIBERADO / BORA? / BRIGA! / OBLITERADOS!
    'Content/gfx/mapblood.xnb',          # pichação CHARLIE / CULPADO
    'Content/gfx/credits_good.xnb',      # painéis do final bom
]
# textura -> PNG traduzido em imagens/pt/
TEX = {'Content/gfx/text.xnb': 'gfx_text.png',
       'Content/gfx/mapblood.xnb': 'gfx_mapblood.png',
       'Content/gfx/credits_good.xnb': 'gfx_credits_good.png'}
