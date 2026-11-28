#!/usr/bin/env bash
# Remonta a Libras de UM episódio depois de mudar glosas_revisao.json (ex.: encurtar_glosas.py).
# Reaproveita os clipes já gravados em %TEMP%\canal_orixas\libras\epNN\raw_*; grava só as glosas novas
# numa pasta nova (raw_<vel>_<hora>, nada é sobrescrito) e troca libras.mov/glosas.json/webm no fim.
# uso: bash ferramentas/libras/libras_remontar.sh ep34
set -u
EP="$1"
LIBR="$(cd "$(dirname "$0")" && pwd)"
RAIZ="$(cd "$LIBR/../.." && pwd)"
E="$RAIZ/episodios/$EP"
REV="$E/libras/glosas_revisao.json"; AUTO="$E/libras/glosas_auto.txt"; TEMPOS="$E/audio/final/tempos.json"
W="$TEMP/canal_orixas/libras/$EP"; mkdir -p "$W/work"
SUF=$(date +%H%M%S)
t0=$(date +%s)
for SP in 2 1.5; do
  # até 3 tentativas; cada uma morre se passar de 25 min (o gravador já travou com o PC lento).
  # Clipes terminados têm meta.json e ficam; a tentativa seguinte grava só o que falta.
  ok=0
  for TENT in 1 2 3; do
    (cd "$W/work" && node "$LIBR/faltam.js" "$REV" "$LIBR/vlibras/signs.txt" "$SP" "lote_$SP.json") > /dev/null || exit 1
    [ "$(cat "$W/work/lote_$SP.json")" = "[]" ] && { ok=1; break; }
    timeout -k 30 1500 node "$LIBR/gravar.mjs" --unity "$LIBR/vlibras/unity" --outroot "$W/raw_${SP/./}_${SUF}_$TENT" \
      --lote "$W/work/lote_$SP.json" --perso "$LIBR/avatar_retinto.json" > "$W/gravar_${SP}_${SUF}_$TENT.log" 2>&1 && { ok=1; break; }
  done
  [ $ok = 1 ] || { echo "$EP erro na gravação $SP"; exit 1; }
done
t1=$(date +%s)
RAWS=$(ls -d "$W"/raw_* | paste -sd, -)
PYTHONIOENCODING=utf-8 python -I "$LIBR/montar_libras.py" "$RAWS" "$TEMPOS" "$REV" "$AUTO" "$W/lib" "$W/seq" > "$W/montar.log" 2>&1 \
  || { echo "$EP erro na montagem: $(tail -2 "$W/montar.log")"; exit 1; }
# cópia da versão anterior (libras.mov, glosas.json, webm) fora do projeto, para poder voltar
BK="$TEMP/canal_orixas/libras/_anterior/$EP"; mkdir -p "$BK"
for f in libras.mov glosas.json libras_252.webm; do [ -f "$E/libras/$f" ] && cp "$E/libras/$f" "$BK/$f"; done
cp "$W/lib/glosas.json" "$E/libras/glosas.json"
cp "$W/lib/libras.mov" "$E/libras/libras.mov.parcial" && mv "$E/libras/libras.mov.parcial" "$E/libras/libras.mov"
rm -f "$E/libras/libras_252.webm"
t2=$(date +%s)
# webm direto pelo ffmpeg (mesmo comando de COMO_WEBM.md); o PowerShell chegou a levar 12 min só para abrir
nice -n 19 ffmpeg -v error -y -i "$E/libras/libras.mov" -an -vf scale=252:336:flags=lanczos -c:v libvpx-vp9 -pix_fmt yuva420p   -b:v 1200k -deadline realtime -cpu-used 8 -row-mt 1 -f webm "$E/libras/libras_252.parcial.webm"   && mv "$E/libras/libras_252.parcial.webm" "$E/libras/libras_252.webm"
t3=$(date +%s)
echo "$EP ok (remontado): gravação $((t1-t0)) s, montagem $((t2-t1)) s, webm $((t3-t2)) s | $(grep -E 'ultimo sinal' "$W/montar.log")"
mkdir -p "$TEMP/canal_orixas/libras/_logs" && cp "$W/montar.log" "$TEMP/canal_orixas/libras/_logs/${EP}_montar.log"
rm -rf "$W"
# disco: o .mov antigo (~500 MB) só fica guardado se o novo não bater com a duração do áudio
DN=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$E/libras/libras.mov")
DA=$(python -I -c "import json,sys;print(json.load(open(sys.argv[1],encoding='utf-8'))['duracao_total'])" "$(cygpath -w "$TEMPOS")")
awk "BEGIN{d=$DN-$DA; exit !(d<0.1 && d>-0.1)}" && rm -f "$BK/libras.mov"
