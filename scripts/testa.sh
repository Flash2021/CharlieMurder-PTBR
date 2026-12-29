# teste do instalador em CÓPIA (teste_inst/jogo), nunca no jogo real
# antes: scripts/montar.py, scripts/monta_instalador.py e ISCC /DTeste instalador/CharlieMurder_PTBR.iss
cd "$(dirname "$0")/.."
ARQS="CharlieMurder.exe pt/CharlieMurder.resources.dll Content/gfx/text.xnb Content/gfx/mapblood.xnb Content/gfx/credits_good.xnb"
A=Content/gfx/text.xnb; T=teste_inst/jogo; D="$(cygpath -w "$PWD/$T")"
prep(){ rm -rf teste_inst; mkdir -p $T/pt $T/Content/gfx; printf x > $T/FNA.dll; for f in $ARQS; do cp backup/$f $T/$f; done; }
est(){ o=0; p=0; x=0; for f in $ARQS; do if cmp -s $T/$f backup/$f; then o=$((o+1)); elif cmp -s $T/$f saida/$f; then p=$((p+1)); else x=$((x+1)); fi; done
       echo "orig $o | PT $p | outro $x | guardados: $(find $T/PTBR_Traducao/original -type f 2>/dev/null | wc -l)"; }
ins(){ MSYS_NO_PATHCONV=1 instalador/saida/teste.exe /VERYSILENT /SUPPRESSMSGBOXES /NORESTART "/DIR=$D" "/LOG=$(cygpath -w $PWD/teste_inst/log_$2.txt)"; echo -n "$1: codigo $? -> "; est; }
des(){ MSYS_NO_PATHCONV=1 $T/PTBR_Traducao/unins000.exe /VERYSILENT /SUPPRESSMSGBOXES /NORESTART; c=$?; sleep 6; echo -n "$1: codigo $c -> "; est; }
prep; echo -n "inicio: "; est
ins instala 1; ins reinstala 2; des desinstala
powershell -NoProfile -Command "\$f=[IO.File]::Open('$D\\CharlieMurder.exe','Open','Read','None'); Start-Sleep 25; \$f.Close()" & sleep 2; ins "jogo aberto" 3; wait; echo -n "depois do jogo fechar: "; est
printf x >> $T/$A; ins "versao diferente" 4; cp backup/$A $T/$A
ins "instala de novo" 5; cp backup/$A $T/$A; ins "Steam restaurou um arquivo" 6
printf x >> $T/$A; des "desinstala com um arquivo atualizado pela Steam"; c1=$(cmp -s $T/$A backup/$A && echo igual || echo diferente); echo "  (arquivo atualizado ficou $c1 ao original; esperado: diferente, nao mexe)"; cp backup/$A $T/$A
echo -n "final: "; est; echo "sobras:"; find $T -type f | grep -v "FNA.dll" | grep -v -F "$(echo $ARQS | tr ' ' '\n' | sed "s#^#$T/#")"
