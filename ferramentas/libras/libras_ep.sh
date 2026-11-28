#!/usr/bin/env bash
# Grava e monta a Libras de um ou mais episódios, um por vez:
#   glosas_revisao.json + audio/final/tempos.json -> libras/libras.mov, libras/glosas.json e libras/libras_252.webm
# Trabalho temporário em %TEMP%\canal_orixas\libras\epNN (apagado no fim, se der certo).
# uso: bash ferramentas/libras/libras_ep.sh ep11 ep12 ...   (pula episódio que já tem libras.mov)
set -u
LIBR="$(cd "$(dirname "$0")" && pwd)"
RAIZ="$(cd "$LIBR/../.." && pwd)"
for EP in "$@"; do
  E="$RAIZ/episodios/$EP"
  if [ -f "$E/libras/libras.mov" ]; then echo "$EP já tem libras.mov, pulei"; continue; fi
  REV="$E/libras/glosas_revisao.json"; AUTO="$E/libras/glosas_auto.txt"; TEMPOS="$E/audio/final/tempos.json"
  for f in "$REV" "$AUTO" "$TEMPOS"; do [ -f "$f" ] || { echo "$EP sem $f"; continue 2; }; done
  W="$TEMP/canal_orixas/libras/$EP"; mkdir -p "$W/work"
  t0=$(date +%s)
  ok=1
  for SP in 2 1.5; do
    (cd "$W/work" && node "$LIBR/faltam.js" "$REV" "$LIBR/vlibras/signs.txt" "$SP" "lote_$SP.json") || { ok=0; break; }
    if [ "$(cat "$W/work/lote_$SP.json")" != "[]" ]; then
      node "$LIBR/gravar.mjs" --unity "$LIBR/vlibras/unity" --outroot "$W/raw_${SP/./}" --lote "$W/work/lote_$SP.json" \
        --perso "$LIBR/avatar_retinto.json" > "$W/gravar_$SP.log" 2>&1 || { echo "$EP erro na gravação $SP (ver $W/gravar_$SP.log)"; ok=0; break; }
    fi
  done
  t1=$(date +%s)
  [ $ok = 1 ] || continue
  RAWS="$W/raw_2"; [ -d "$W/raw_15" ] && RAWS="$RAWS,$W/raw_15"
  PYTHONIOENCODING=utf-8 python -I "$LIBR/montar_libras.py" "$RAWS" "$TEMPOS" "$REV" "$AUTO" "$W/lib" "$W/seq" > "$W/montar.log" 2>&1 \
    || { echo "$EP erro na montagem: $(tail -2 "$W/montar.log")"; continue; }
  cp "$W/lib/glosas.json" "$E/libras/glosas.json"
  cp "$W/lib/libras.mov" "$E/libras/libras.mov.parcial" && mv "$E/libras/libras.mov.parcial" "$E/libras/libras.mov"
  t2=$(date +%s)
  powershell -NoProfile -ExecutionPolicy Bypass -File "$(cygpath -w "$LIBR/webm_252.ps1")" "$EP" > /dev/null
  t3=$(date +%s)
  echo "$EP ok: gravação $((t1-t0)) s, montagem $((t2-t1)) s, webm $((t3-t2)) s, total $((t3-t0)) s | $(grep -E 'ultimo sinal' "$W/montar.log")"
  mkdir -p "$TEMP/canal_orixas/libras/_logs" && cp "$W/montar.log" "$TEMP/canal_orixas/libras/_logs/${EP}_montar.log"
  rm -rf "$W"
done
