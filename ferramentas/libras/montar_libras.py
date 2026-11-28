# Monta a faixa de Libras do episódio a partir dos clipes brutos gravados por gravar.mjs.
# 1) recorta cada clipe pelo movimento;
# 2) cada fala tem uma cadeia de glosas do mais enxuto (nível 0) ao completo; começa tudo no nível 0 a 2x,
#    os "passos" do JSON devolvem palavras na ordem de prioridade (cada um só se ainda couber) e depois tenta 1,5x;
# 3) posiciona com atraso permitido: início = max(início da fala, fim do clipe anterior + 0,15 s); último fim <= --fim-max;
# 4) copia os clipes para libras/<id>, grava libras.mov (ProRes 4444 com alfa), libras_preview.mp4 e glosas.json.
# uso: python -I montar_libras.py <raw1,raw2,...> <tempos.json> <glosas.json> <glosas_auto.txt> <pasta_libras> <pasta_seq> [--fim-max s] [--so-plano]
import sys, os, re, json, glob, math, shutil, subprocess
from PIL import Image, ImageChops

RAWS, TEMPOS, REV, AUTO, LIB, SEQ = sys.argv[1:7]
RAWS = RAWS.split(",")
SO_PLANO = "--so-plano" in sys.argv
FPS, GAP_F = 24, math.ceil(0.15 * 24)  # 0,15 s -> 4 quadros
tempos = json.load(open(TEMPOS, encoding="utf-8"))
TOTAL_F = round(tempos["duracao_total"] * FPS)  # 85,86 s -> 2061 quadros
FIM_MAX_S = (
    float(sys.argv[sys.argv.index("--fim-max") + 1])
    if "--fim-max" in sys.argv
    else tempos["duracao_total"] - 0.3
)
FIM_MAX_F = math.floor(FIM_MAX_S * FPS + 1e-9)
rev = json.load(open(REV, encoding="utf-8"))
auto = {}
for ln in open(AUTO, encoding="utf-8"):
    m = re.match(r"^(L\d\d\w?) \([\d.]+s\) (.*?)(\s+\| fora.*)?$", ln.rstrip("\n"))
    if m:
        auto[m.group(1)] = m.group(2).strip()
falas = tempos["falas"]
ids = [f["id"] for f in falas]


def dif(a, b):
    """pixels que mudaram (limiar 20) entre duas imagens em 180x240"""
    return (
        ImageChops.difference(a, b)
        .convert("L")
        .point(lambda v: 255 if v > 20 else 0)
        .histogram()[255]
    )


def recorte(pasta):
    """primeiro e último quadro do gesto; ignora piscadas soltas (blocos de movimento com menos de 3 quadros)"""
    arqs = sorted(glob.glob(os.path.join(pasta, "f_*.png")))
    ims = [Image.open(a).convert("RGB").resize((180, 240)) for a in arqs]
    mov = [0] + [dif(ims[i], ims[i - 1]) for i in range(1, len(ims))]
    blocos, cur = [], []
    for i in (i for i, v in enumerate(mov) if v > 40):
        if cur and i - cur[-1] > 4:
            blocos.append(cur)
            cur = []
        cur.append(i)
    blocos = [b for b in blocos + [cur] if len(b) >= 3]
    a, b = max(blocos[0][0] - 1, 0), min(blocos[-1][-1] + 1, len(arqs) - 1)
    return arqs[a : b + 1]


clipes = {}  # (glosa, velocidade) -> lista de quadros recortados; a glosa de cada gravação vem do meta.json dela
for raw in RAWS:
    for m in glob.glob(os.path.join(raw, "*", "meta.json")):
        j = json.load(open(m, encoding="utf-8"))
        clipes[(j["glosa"], j["speed"])] = recorte(os.path.dirname(m))
clip = lambda i, v, sp: clipes[(rev["falas"][i][v][0], sp)]


def agenda(var, vel):
    out, fim_ant = [], -(10**9)
    for f in falas:
        n = len(clip(f["id"], var[f["id"]], vel[f["id"]]))
        ini = max(round(f["inicio"] * FPS), fim_ant + GAP_F)
        out.append((f, ini, ini + n))
        fim_ant = ini + n
    return out


# sincronia: nenhuma fala começa mais que --atraso-max s depois da narração (padrão 4 s);
# as palavras só voltam (passos, 1,5x) se couberem sem passar disso
ATR_F = round(
    (
        float(sys.argv[sys.argv.index("--atraso-max") + 1])
        if "--atraso-max" in sys.argv
        else 4.0
    )
    * FPS
)
cabe_fim = lambda pl: pl[-1][2] <= FIM_MAX_F
atraso_ok = lambda pl: all(ini - round(f["inicio"] * FPS) <= ATR_F for f, ini, _ in pl)
cabe = lambda pl: cabe_fim(pl) and atraso_ok(pl)
var, vel = {i: 0 for i in ids}, {i: 2 for i in ids}
plano = agenda(var, vel)
if not cabe_fim(plano):
    sys.exit("nem o nível 0 a 2x cabe")
if not atraso_ok(plano):
    # o nível 0 já atrasa demais: segue só com o limite do fim e avisa (precisa de glosa mais curta)
    print(
        f"AVISO: atraso acima de {ATR_F / FPS:.1f}s já no nível 0 a 2x; encurtar glosas"
    )
    # palavras só voltam se não piorarem o maior atraso do nível 0
    ATR_F = max(ini - round(f["inicio"] * FPS) for f, ini, _ in plano)


def tenta(d, i, novo):
    """troca d[i] por novo e mantém se ainda couber"""
    global plano
    velho, d[i] = d[i], novo
    pl = agenda(var, vel)
    if cabe(pl):
        plano = pl
        return True
    d[i] = velho
    return False


for i, v in rev[
    "passos"
]:  # devolve palavras na ordem de prioridade; a cadeia exige o nível anterior
    if var[i] == v - 1:
        tenta(var, i, v)
for i in ids:  # prefere 1,5x onde houver gravação e couber
    if (rev["falas"][i][var[i]][0], 1.5) in clipes:
        tenta(vel, i, 1.5)
faltam_15 = [
    rev["falas"][i][var[i]][0]
    for i in ids
    if vel[i] == 2 and (rev["falas"][i][var[i]][0], 1.5) not in clipes
]

for f, ini, fim in plano:
    i = f["id"]
    print(
        f"{i} v{var[i]} {vel[i]}x fala {f['inicio']:6.2f}-{f['fim']:6.2f} video {ini / FPS:6.2f}-{fim / FPS:6.2f} atraso {ini / FPS - f['inicio']:+6.2f}s | {rev['falas'][i][var[i]][0]}"
    )
ultimo = plano[-1][2]
pior_atraso = max(ini / FPS - f["inicio"] for f, ini, _ in plano)
print(
    f"ultimo sinal termina em {ultimo / FPS:.2f}s (limite {FIM_MAX_F / FPS:.2f}s) -> {'CABE' if cabe_fim(plano) else 'NAO CABE'} | atraso max {pior_atraso:.2f}s"
)
print("sem gravação a 1,5x:", "|".join(faltam_15))
if SO_PLANO:
    sys.exit(0)

# clipes escolhidos -> libras/Lxx (renumerados); linha do tempo -> pasta SEQ (hardlinks); repouso entre as falas
repouso = os.path.join(RAWS[0], "repouso.png")
linha = [repouso] * TOTAL_F
for f, ini, fim in plano:
    dst = os.path.join(LIB, f["id"])
    shutil.rmtree(dst, ignore_errors=True)
    os.makedirs(dst)
    for k, src in enumerate(clip(f["id"], var[f["id"]], vel[f["id"]])):
        shutil.copyfile(src, os.path.join(dst, f"f_{k:04d}.png"))
        linha[ini + k] = os.path.join(dst, f"f_{k:04d}.png")
shutil.copyfile(repouso, os.path.join(LIB, "repouso.png"))
shutil.rmtree(SEQ, ignore_errors=True)
os.makedirs(SEQ)
# emendas: o repouso de cada gravação varia uns pixels (respiração do idle); funde 3 quadros nas bordas de cada clipe
mistura, rep_img = {}, Image.open(repouso).convert("RGBA")
for _, ini, fim in plano:
    for j in range(3):
        mistura[ini + j] = mistura[fim - 1 - j] = (j + 1) / 4
for t, src in enumerate(linha):
    dst = os.path.join(SEQ, f"s_{t:04d}.png")
    if t in mistura:
        Image.blend(rep_img, Image.open(src).convert("RGBA"), mistura[t]).save(dst)
    else:
        os.link(src, dst)

# emendas: primeiro e último quadro de cada clipe contra o quadro de repouso
r = Image.open(repouso).convert("RGB").resize((180, 240))
pior = max(
    dif(Image.open(linha[k]).convert("RGB").resize((180, 240)), r)
    for _, ini, fim in plano
    for k in (ini, fim - 1)
)
print(f"maior diferença de emenda contra o repouso: {pior} px de 43200")

mov, prev = os.path.join(LIB, "libras.mov"), os.path.join(LIB, "libras_preview.mp4")
seq = os.path.join(SEQ, "s_%04d.png")
ff = ["ffmpeg", "-y", "-v", "error"]
subprocess.run(
    ff
    + [
        "-framerate",
        "24",
        "-i",
        seq,
        "-frames:v",
        str(TOTAL_F),
        "-c:v",
        "prores_ks",
        "-profile:v",
        "4444",
        "-pix_fmt",
        "yuva444p10le",
        "-alpha_bits",
        "16",
        "-vendor",
        "apl0",
        mov,
    ],
    check=True,
)
subprocess.run(
    ff
    + [
        "-f",
        "lavfi",
        "-i",
        f"color=c=0x00FF00:s=720x960:r=24:d={TOTAL_F / FPS}",
        "-framerate",
        "24",
        "-i",
        seq,
        "-filter_complex",
        "[0][1]overlay=format=auto,format=yuv420p",
        "-frames:v",
        str(TOTAL_F),
        "-c:v",
        "libx264",
        "-crf",
        "20",
        "-preset",
        "medium",
        prev,
    ],
    check=True,
)

lista = []
for f, ini, fim in plano:
    i = f["id"]
    usada, nota = rev["falas"][i][var[i]]
    lista.append(
        {
            "id": i,
            "texto": f["texto"],
            "glosa_automatica": auto.get(i),
            "glosa_revisada": rev["falas"][i][-1][0],
            "glosa_usada": usada,
            "faltou": nota or None,
            "datilologia": [t for t in usada.split() if t in rev["datilologia"]],
            "velocidade": vel[i],
            "inicio_fala": f["inicio"],
            "fim_fala": f["fim"],
            "inicio_video": round(ini / FPS, 3),
            "fim_video": round(fim / FPS, 3),
            "atraso_s": round(ini / FPS - f["inicio"], 3),
            "duracao_sinal_s": round((fim - ini) / FPS, 3),
        }
    )
json.dump(
    {
        "fps": FPS,
        "quadros": TOTAL_F,
        "duracao_s": round(TOTAL_F / FPS, 3),
        "largura": 720,
        "altura": 960,
        "avatar": "icaro (VLibras widget v7.12.2), personalizado: pele retinta e roupa branca (ferramentas/libras/avatar_retinto.json)",
        "dicionario": "2018.3.1",
        "regra": f"início = max(início da fala, fim anterior + 0,15 s); último fim <= {FIM_MAX_S:.2f} s; repouso entre falas",
        "falas": lista,
    },
    open(os.path.join(LIB, "glosas.json"), "w", encoding="utf-8"),
    ensure_ascii=False,
    indent=1,
)
print("ok:", mov, prev)
