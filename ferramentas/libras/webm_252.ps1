# Gera episodios/epNN/libras/libras_252.webm a partir de libras.mov (VP9 com alfa, 252x336, 24 fps),
# um episodio por vez, com o ffmpeg em prioridade baixa (Idle). Ver COMO_WEBM.md.
# uso (PowerShell): .\webm_252.ps1 ep06 ep07 ...
param([Parameter(ValueFromRemainingArguments = $true)][string[]]$eps)
$raiz = Split-Path (Split-Path $PSScriptRoot)
foreach ($ep in $eps) {
    $dir = Join-Path $raiz "episodios\$ep\libras"
    $mov = Join-Path $dir "libras.mov"
    $out = Join-Path $dir "libras_252.webm"
    $tmp = Join-Path $dir "libras_252.parcial.webm"
    if (-not (Test-Path $mov)) { Write-Output "$ep sem libras.mov, pulei"; continue }
    if (Test-Path $out) { Write-Output "$ep ja tem libras_252.webm, pulei"; continue }
    $a = @('-y', '-v', 'error', '-i', "`"$mov`"", '-an', '-vf', 'scale=252:336:flags=lanczos',
        '-c:v', 'libvpx-vp9', '-pix_fmt', 'yuva420p', '-b:v', '1200k', '-deadline', 'realtime', '-cpu-used', '8',
        '-row-mt', '1', '-f', 'webm', "`"$tmp`"")
    $t = [Diagnostics.Stopwatch]::StartNew()
    $p = Start-Process ffmpeg -ArgumentList $a -NoNewWindow -PassThru
    $null = $p.Handle  # sem isso o ExitCode volta vazio no PowerShell 5.1
    try { $p.PriorityClass = 'Idle' } catch {}
    $p.WaitForExit()
    $t.Stop()
    if ($p.ExitCode -ne 0) { Write-Output "$ep ERRO ffmpeg $($p.ExitCode)"; continue }
    Move-Item -Force $tmp $out
    Write-Output ("{0} ok em {1:N0} s" -f $ep, $t.Elapsed.TotalSeconds)
}
