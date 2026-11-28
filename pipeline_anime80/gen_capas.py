# Gera as capas anime80 de cada episódio (sem créditos: só Pillow).
# uso: python gen_capas.py [NN ...]   (sem argumentos: 1 a 55)
# Saída: VIDEOS FINAIS/<Série>/capas/Ep NN - ....jpg (1080x1920) e "... (YouTube).jpg" (1280x720)
import ast
import glob
import os
import re
import sys

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
FONT = r"C:\Windows\Fonts\ariblk.ttf"
GOLD, WHITE, EDGE = (255, 210, 72), (255, 255, 255), (30, 14, 40)

# plano de capa escolhido à mão quando o automático (plano da legenda dourada) não é o melhor
ESCOLHA = {35: 4, 44: 2, 1: 3, 2: 2, 3: 0, 4: 4, 5: 1, 8: 2, 9: 5, 11: 6, 12: 3, 13: 2, 30: 3, 31: 3, 32: 5, 33: 4, 34: 3, 37: 6, 40: 4, 42: 2, 43: 2, 45: 2, 46: 6, 47: 1, 50: 0, 51: 3, 52: 4, 53: 2, 54: 2}


def planos(ep):
    """Lista de (imagem, centro final, zoom final, tem_legenda) de cada plano do epNN.py."""
    src = open(os.path.join(HERE, f"ep{ep:02d}.py"), encoding="utf-8").read()
    out = []
    for bloco in re.split(r"\n    (?:if|elif) i == \d+:", src)[1:]:
        m = re.search(
            r"pan\(ROOT \+ '([^']+)', u, \(([\d.]+), ([\d.]+)\), \(([\d.]+), ([\d.]+)\), ([\d.]+), ([\d.]+)\)",
            bloco,
        )
        if not m:
            continue
        a = [float(x) for x in m.groups()[1:]]
        out.append((m.group(1), (a[2], a[3]), a[5], "text(fr," in bloco))
    title = ast.literal_eval(re.search(r"^TITLE = (.*)$", src, re.M).group(1))
    return out, title


def recorte(img, cx, cy, W, H, zoom=1.0):
    sw, sh = img.size
    s = max(W / sw, H / sh) * zoom
    w, h = W / s, H / s
    x0 = min(max(sw * cx - w / 2, 0), sw - w)
    y0 = min(max(sh * cy - h / 2, 0), sh - h)
    return img.transform((W, H), Image.EXTENT, (x0, y0, x0 + w, y0 + h), Image.BICUBIC)


def fonte(size):
    return ImageFont.truetype(FONT, size)


def caber(d, s, size, largura):
    while size > 30 and d.textlength(s, font=fonte(size)) > largura:
        size -= 4
    return fonte(size)


def escreve(d, x, y, s, f, cor, centro=None, borda=8):
    if centro is not None:
        x = centro - d.textlength(s, font=f) / 2
    d.text(
        (x + 5, y + 7),
        s,
        font=f,
        fill=(0, 0, 0, 160),
        stroke_width=borda,
        stroke_fill=(0, 0, 0, 160),
    )
    d.text((x, y), s, font=f, fill=cor, stroke_width=borda, stroke_fill=EDGE)


def faixa_topo(im, altura, forca=150):
    W, H = im.size
    g = (
        Image.linear_gradient("L")
        .resize((W, altura))
        .point(lambda v: int((255 - v) / 255 * forca))
    )
    camada = Image.new("RGBA", (W, altura), (20, 8, 30, 0))
    camada.putalpha(g)
    im.alpha_composite(camada, (0, 0))


def linhas_titulo(title):
    serie = title[0][0].replace("·", "·")
    brancas = [s for s, z, c in title if c == "w"]
    texto = " ".join(brancas)
    # reagrupa em no máximo 3 linhas equilibradas (~14 caracteres)
    palavras, linhas, cur = texto.split(), [], ""
    for p in palavras:
        if cur and len(cur) + 1 + len(p) > 14:
            linhas.append(cur)
            cur = p
        else:
            cur = (cur + " " + p).strip()
    linhas.append(cur)
    while len(linhas) > 3:
        ultima = linhas.pop()
        linhas[-1] = linhas[-1] + " " + ultima
    return serie, linhas


def serie_txt(ep, serie_raw):
    if serie_raw.startswith("PARTE"):
        return "A CRIAÇÃO · " + serie_raw
    return serie_raw


def gera(ep):
    ps, title = planos(ep)
    if ep in ESCOLHA:
        k = ESCOLHA[ep]
    else:
        k = next((i for i, p in enumerate(ps) if p[3]), 1 if len(ps) > 1 else 0)
    img_path, (cx, cy), zoom, _ = ps[k]
    img = Image.open(os.path.join(BASE, img_path)).convert("RGB")
    img = ImageEnhance.Brightness(img).enhance(1.06)
    img = ImageEnhance.Color(img).enhance(1.08)
    serie_raw, linhas = linhas_titulo(title)
    topo = serie_txt(ep, serie_raw)

    video = glob.glob(os.path.join(BASE, "VIDEOS FINAIS", "*", f"Ep {ep:02d} - *.mp4"))
    assert len(video) == 1, (ep, video)
    pasta = os.path.join(os.path.dirname(video[0]), "capas")
    os.makedirs(pasta, exist_ok=True)
    nome = os.path.splitext(os.path.basename(video[0]))[0]

    # 9:16 (TikTok / Shorts / Reels): texto numa faixa no topo; a cena inteira fica abaixo dela,
    # para o texto nunca cobrir o rosto. A faixa é a própria cena desfocada e escurecida.
    T = 600
    fundo = recorte(img, 0.5, 0.15, 1080, 1920, 1.0).filter(ImageFilter.GaussianBlur(28))
    fundo = ImageEnhance.Brightness(fundo).enhance(0.78).convert("RGBA")
    sw, sh = img.size
    ch = sw * (1920 - T) / 1080  # altura da janela da imagem que cabe abaixo da faixa
    y0 = min(max(0.0, sh * min(cy, 0.42) - ch * 0.42), sh - ch)
    cena = img.crop((0, int(y0), sw, int(y0 + ch))).resize((1080, 1920 - T), Image.LANCZOS).convert("RGBA")
    m = Image.linear_gradient("L").resize((1080, 1920 - T)).point(lambda val: 255 if val > 40 else int(val / 40 * 255))
    fundo.paste(cena, (0, T), m)
    v = fundo
    d = ImageDraw.Draw(v)
    f1 = caber(d, topo, 62, 960)
    linhas_f = [caber(d, s_, 118, 1000) for s_ in linhas]
    alto = int(f1.size * 1.45) + sum(int(f.size * 1.12) for f in linhas_f)
    y = max(60, (T - alto) // 2)
    escreve(d, 0, y, topo, f1, GOLD, centro=540, borda=7)
    y += int(f1.size * 1.45)
    for s_, f in zip(linhas, linhas_f):
        escreve(d, 0, y, s_, f, WHITE, centro=540, borda=10)
        y += int(f.size * 1.12)
    v.convert("RGB").save(os.path.join(pasta, nome + ".jpg"), quality=92)

    # 16:9 (miniatura do YouTube): texto à esquerda sobre a cena desfocada; cena nítida à direita
    h = recorte(img, 0.5, 0.4, 1280, 720, 1.0).filter(ImageFilter.GaussianBlur(24))
    h = ImageEnhance.Brightness(h).enhance(0.72).convert("RGBA")
    L = 620
    ch = sw * 720 / (1280 - L)
    y0 = min(max(0.0, sh * min(cy, 0.42) - ch * 0.4), sh - ch)
    cena = img.crop((0, int(y0), sw, int(y0 + ch))).resize((1280 - L, 720), Image.LANCZOS).convert("RGBA")
    m = Image.linear_gradient("L").rotate(90, expand=True).transpose(Image.FLIP_LEFT_RIGHT).resize((1280 - L, 720))
    m = m.point(lambda val: 255 if val > 50 else int(val / 50 * 255))
    h.paste(cena, (L, 0), m)
    d = ImageDraw.Draw(h)
    f1 = caber(d, topo, 42, L - 70)
    linhas_f = [caber(d, s_, 92, L - 60) for s_ in linhas]
    alto = int(f1.size * 1.5) + sum(int(f.size * 1.12) for f in linhas_f)
    y = (720 - alto) // 2
    escreve(d, 50, y, topo, f1, GOLD, borda=5)
    y += int(f1.size * 1.5)
    for s_, f in zip(linhas, linhas_f):
        escreve(d, 50, y, s_, f, WHITE, borda=8)
        y += int(f.size * 1.12)
    h.convert("RGB").save(os.path.join(pasta, nome + " (YouTube).jpg"), quality=92)
    return os.path.join(pasta, nome + ".jpg")


if __name__ == "__main__":
    eps = [int(a) for a in sys.argv[1:]] or list(range(1, 56))
    for e in eps:
        sys.stdout.write(f"{e} {gera(e)}\n")
