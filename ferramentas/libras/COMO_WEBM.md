# libras_252.webm

Versão leve da janela de Libras, feita a partir de `episodios/epNN/libras/libras.mov` (ProRes 4444 com alfa, 720×960).
Sai em VP9 com canal alfa (`alpha_mode=1`), 252×336, 24 fps e com a mesma duração do `.mov`.

## Comando

É o mesmo usado nos Ep. 02 a 05:

```
ffmpeg -i libras.mov -vf scale=252:336:flags=lanczos -c:v libvpx-vp9 -pix_fmt yuva420p -b:v 1200k -deadline realtime -cpu-used 8 -row-mt 1 -an libras/libras_252.webm
```

O script `webm_252.ps1` roda esse comando no PowerShell, um episódio por vez e com o ffmpeg em prioridade baixa (Idle).
Ele pula o episódio que já tem o webm ou que não tem `libras.mov`, grava em `libras_252.parcial.webm` e só renomeia no fim:

```powershell
& ".\ferramentas\libras\webm_252.ps1" ep06 ep07
```

## Observações

- `yuva420p` grava o alfa. O ffprobe mostra `yuv420p` com a tag `alpha_mode=1`, e isso é normal no VP9.
- Para ler o alfa ao decodificar, force o decodificador libvpx: `ffmpeg -c:v libvpx-vp9 -i libras_252.webm ...`.
