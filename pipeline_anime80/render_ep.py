# Renderiza um episódio anime80 no PC (Windows ou Linux).
# uso: python render_ep.py NN [--still]      (rodar de dentro de pipeline_anime80)
# Lê: episodios/epNN/** tempos.json e mix.wav, episodios/epNN/libras/libras_252.webm, imagens em episodios/*/anime80/arte/cenarios
# Escreve: VIDEOS FINAIS/<Série>/Ep NN - [Parte N - ]Título.mp4
import os, sys, json, glob, re, subprocess, shutil, time

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.environ.get("BASE", os.path.dirname(HERE))  # pasta "Canal dark Orixas"
FONT = os.environ.get("FONT") or next(
    (
        f
        for f in [
            r"C:\Windows\Fonts\ariblk.ttf",
            "/usr/share/fonts/opentype/inter/Inter-Black.otf",
        ]
        if os.path.exists(f)
    ),
    None,
)
ep = int(sys.argv[1])
E = f"ep{ep:02d}"
SCRIPT = os.path.join(HERE, f"{E}.py")
TMP = os.path.join(os.environ.get("TMPR", os.path.join(BASE, "_render_tmp")), E)
os.makedirs(TMP, exist_ok=True)


def find(pat):
    r = sorted(
        glob.glob(os.path.join(BASE, "episodios", E, "**", pat), recursive=True),
        key=os.path.getmtime,
        reverse=True,
    )
    return r[0] if r else None


# tempos: aceita {"falas":{"L01":{"ini","fim"}}} ou lista [{"id","inicio","fim"}]
tp = find("tempos.json")
assert tp, "sem tempos.json"
T = json.load(open(tp, encoding="utf-8"))
fl = T.get("falas", T)
if isinstance(fl, list):
    F = {
        x["id"]: {"ini": float(x.get("inicio", x.get("ini"))), "fim": float(x["fim"])}
        for x in fl
    }
else:
    F = {
        k: {"ini": float(v.get("ini", v.get("inicio"))), "fim": float(v["fim"])}
        for k, v in fl.items()
    }
mix = find("mix.wav")
assert mix, "sem mix.wav"
dur = float(
    subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "csv=p=0",
            mix,
        ],
        capture_output=True,
        text=True,
    ).stdout.strip()
)
total = round(max(dur, max(v["fim"] for v in F.values()) + 7.0), 2)
json.dump(
    {"falas": F, "duracao_total": total},
    open(os.path.join(TMP, "tempos.json"), "w"),
    indent=1,
)

env = dict(
    os.environ,
    ROOT=BASE + os.sep,
    OUT=TMP,
    TEMPOS=os.path.join(TMP, "tempos.json"),
    PYTHONPATH=HERE,
    PYTHONIOENCODING="utf-8",
)
if FONT:
    env["FONT"] = FONT
# caminhos das imagens no script usam '/', o Windows aceita
LIB = os.path.join(HERE, "animelib.py")
if "--still" in sys.argv:
    m = re.search(r"GROUPS = (.*)", open(SCRIPT, encoding="utf-8").read())
    groups = eval(m.group(1))
    sys.path.insert(0, HERE)
    cuts = (
        [0.0]
        + [
            round((F[a[-1]]["fim"] + F[b[0]]["ini"]) / 2, 3)
            for a, b in zip(groups, groups[1:])
        ]
        + [total]
    )
    ts = [str(round((a + b) / 2, 2)) for a, b in zip(cuts, cuts[1:])]
    subprocess.run([sys.executable, LIB, SCRIPT, "still"] + ts, env=env, check=True)
    print("stills em", TMP)
    sys.exit()

N = int(round(total * 24))
K = int(os.environ.get("PROCS", "4"))
Q = (N + K - 1) // K
t0 = time.time()
ps = []
for k in range(K):
    a, b = k * Q, min(N, (k + 1) * Q)
    ps.append(
        subprocess.Popen(
            [
                sys.executable,
                LIB,
                SCRIPT,
                "seg",
                str(a),
                str(b),
                os.path.join(TMP, f"seg{k}.mp4"),
            ],
            env=env,
        )
    )
for p in ps:
    assert p.wait() == 0, "falha num segmento"
with open(os.path.join(TMP, "list.txt"), "w") as f:
    for k in range(K):
        f.write(f"file 'seg{k}.mp4'\n")

# destino
head = open(SCRIPT, encoding="utf-8").readline()
tit = re.sub(r"^# Ep\. \d+:\s*(Ep\. \d+:\s*)?", "", head).split("  (gerado")[0].strip()
m = re.match(r"(A Criação|Origens|Nações|Dúvidas)[,:]?\s*(?:Parte (\d+):\s*)?(.*)", tit)
serie, parte, nome = (
    (m.group(1), m.group(2), m.group(3)) if m else ("Origens", None, tit)
)
nome = re.sub(r'[\\/:*?"<>|]', "", nome).strip().rstrip(".")
fn = f"Ep {ep:02d} - " + (f"Parte {parte} - " if parte else "") + nome + ".mp4"
dst_dir = os.path.join(
    os.environ.get("DST") or os.path.join(BASE, "VIDEOS FINAIS"), serie
)
os.makedirs(
    dst_dir, exist_ok=True
)  # DST: outra pasta de saída (ex.: versão nova sem tocar na antiga)
out = os.path.join(TMP, "final.mp4")
lib = os.path.join(BASE, "episodios", E, "libras", "libras_252.webm")
cmd = [
    "ffmpeg",
    "-y",
    "-loglevel",
    "error",
    "-f",
    "concat",
    "-safe",
    "0",
    "-i",
    os.path.join(TMP, "list.txt"),
]
if os.path.exists(lib):
    cmd += [
        "-c:v",
        "libvpx-vp9",
        "-i",
        lib,
        "-i",
        mix,
        "-filter_complex",
        "[0:v]drawbox=x=678:y=1164:w=252:h=336:color=black@0.38:t=fill[b];[1:v]scale=252:336:flags=lanczos,format=yuva420p[lb];[b][lb]overlay=678:1164:eof_action=pass,format=yuv420p[v]",
        "-map",
        "[v]",
        "-map",
        "2:a",
    ]
else:
    print("AVISO: sem Libras")
    cmd += ["-i", mix, "-map", "0:v", "-map", "1:a"]
cmd += [
    "-c:v",
    "libx264",
    "-preset",
    "slow",
    "-crf",
    "19",
    "-maxrate",
    "14M",
    "-bufsize",
    "28M",
    "-profile:v",
    "high",
    "-r",
    "24",
    "-c:a",
    "aac",
    "-b:a",
    "192k",
    "-ar",
    "48000",
    "-t",
    str(total),
    "-movflags",
    "+faststart",
    out,
]
subprocess.run(cmd, check=True)
subprocess.run(["ffmpeg", "-v", "error", "-i", out, "-f", "null", "-"], check=True)
for old in glob.glob(os.path.join(dst_dir, f"Ep {ep:02d} - *.mp4")):
    os.remove(old)
shutil.move(out, os.path.join(dst_dir, fn))
for k in range(K):
    try:
        os.remove(os.path.join(TMP, f"seg{k}.mp4"))
    except OSError:
        pass
print(f"OK {fn} ({total:.1f} s) em {time.time() - t0:.0f} s -> {dst_dir}")
