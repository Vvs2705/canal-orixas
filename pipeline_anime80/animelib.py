# Ep. 1 "A Criação do Mundo" — estilo anime anos 80 (cel-anime-80s do Lemo-Opuscar).
# Cenários e cels gerados por IA, animados em código: câmera e luz a 24 fps, personagens em "doses de 2" (12 fps).
import math, sys, os, random, subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageFont, ImageEnhance
import numpy as np

W, H, FPS = 1080, 1920, 24
TOTAL = 90.0


def ease(x):
    x = max(0, min(1, x))
    return x * x * (3 - 2 * x)


def lerp(a, b, x):
    return a + (b - a) * x


def step12(t):
    return math.floor(t * 12) / 12  # personagem em doses de 2


_cache = {}


def img(p, mode="RGB"):
    k = (p, mode)
    if k not in _cache:
        _cache[k] = Image.open(p).convert(mode)
    return _cache[k]


def cam(src, cx, cy, zoom):
    """Recorte de câmera: centro (cx,cy) em px da fonte, zoom relativo a 'cobrir a tela'."""
    sw, sh = src.size
    base = max(W / sw, H / sh)
    s = base * zoom
    w, h = W / s, H / s
    x0 = min(max(cx - w / 2, 0), sw - w)
    y0 = min(max(cy - h / 2, 0), sh - h)
    return src.transform((W, H), Image.EXTENT, (x0, y0, x0 + w, y0 + h), Image.BILINEAR)


def cel(frame, glow, c, x, y, h, rot=0.0, sweep=None, alpha=1.0):
    """Cola um cel recortado com pé/centro-baixo em (x,y), altura h. sweep=0..1 faixa de luz atravessando."""
    s = h / c.height
    cc = c.resize((max(1, int(c.width * s)), int(h)), Image.BILINEAR)
    if rot:
        cc = cc.rotate(rot, Image.BILINEAR, expand=True)
    if sweep is not None and 0 <= sweep <= 1:
        band = Image.new("L", cc.size, 0)
        d = ImageDraw.Draw(band)
        bx = lerp(-0.6, 1.6, sweep) * cc.width
        bw = cc.width * 0.18
        d.polygon(
            [
                (bx, 0),
                (bx + bw, 0),
                (bx + bw - cc.height * 0.5, cc.height),
                (bx - cc.height * 0.5, cc.height),
            ],
            fill=150,
        )
        band = band.filter(ImageFilter.GaussianBlur(6))
        band = ImageChops.multiply(band, cc.getchannel("A"))
        light = Image.new("RGBA", cc.size, (255, 244, 210, 0))
        light.putalpha(band)
        cc = cc.copy()
        cc.alpha_composite(light)
        glow.alpha_composite(Image.new("RGBA", glow.size, (0, 0, 0, 0)))
    if alpha < 1:
        a = cc.getchannel("A").point(lambda v: int(v * alpha))
        cc.putalpha(a)
    frame.alpha_composite(cc, (int(x - cc.width / 2), int(y - cc.height)))


def radial(size, r, col, a):
    g = Image.new("RGBA", size, col + (0,))
    m = Image.new("L", size, 0)
    d = ImageDraw.Draw(m)
    cx, cy = size[0] / 2, size[1] / 2
    for i in range(24, 0, -1):
        rr = r * i / 24
        d.ellipse(
            (cx - rr, cy - rr, cx + rr, cy + rr),
            fill=int(a * (1 - i / 24) ** 1.6 * 255),
        )
    g.putalpha(m.filter(ImageFilter.GaussianBlur(r / 10)))
    return g


GLOW_BIG = None


def glow_at(frame, x, y, r, col=(255, 236, 180), a=0.9):
    g = radial((int(r * 2), int(r * 2)), r, col, a)
    frame.alpha_composite(g, (int(x - r), int(y - r)))


RAYS = None


def rays_layer():
    global RAYS
    if RAYS is None:
        S = 2600
        m = Image.new("L", (S, S), 0)
        d = ImageDraw.Draw(m)
        c = S / 2
        rnd = random.Random(7)
        for i in range(36):
            a0 = i / 36 * 2 * math.pi + rnd.uniform(-0.03, 0.03)
            wd = rnd.uniform(0.02, 0.05)
            d.polygon(
                [
                    (c, c),
                    (c + math.cos(a0 - wd) * S, c + math.sin(a0 - wd) * S),
                    (c + math.cos(a0 + wd) * S, c + math.sin(a0 + wd) * S),
                ],
                fill=rnd.randint(40, 110),
            )
        m = m.filter(ImageFilter.GaussianBlur(10))
        fall = Image.new("L", (S, S), 0)
        fd = ImageDraw.Draw(fall)
        for i in range(40, 0, -1):
            rr = c * i / 40
            fd.ellipse(
                (c - rr, c - rr, c + rr, c + rr), fill=int(255 * (1 - i / 40) ** 0.8)
            )
        m = ImageChops.multiply(m, fall.filter(ImageFilter.GaussianBlur(30)))
        RAYS = m
    return RAYS


def particles(frame, t, seed, n, area, col=(255, 245, 210), rise=60, size=(3, 8)):
    rnd = random.Random(seed)
    d = ImageDraw.Draw(frame)
    x0, y0, x1, y1 = area
    for i in range(n):
        px = rnd.uniform(x0, x1)
        py = rnd.uniform(y0, y1)
        sp = rnd.uniform(0.5, 1.5)
        ph = rnd.uniform(0, 6.28)
        sz = rnd.uniform(*size)
        y = y0 + ((py - y0 - t * rise * sp) % (y1 - y0))
        x = px + math.sin(t * 1.3 + ph) * 14
        tw = 0.5 + 0.5 * math.sin(t * 5 * sp + ph)
        d.ellipse((x - sz, y - sz, x + sz, y + sz), fill=col + (int(120 + 135 * tw),))


FONT = os.environ.get("FONT", "/usr/share/fonts/opentype/inter/Inter-Black.otf")
_fonts = {}


def text(frame, s, size, y, col, a):
    if a <= 0:
        return
    sz = size
    while True:  # encolhe a fonte até a linha caber na largura (margem de 50 px)
        if sz not in _fonts:
            _fonts[sz] = ImageFont.truetype(FONT, sz)
        f = _fonts[sz]
        if sz <= 24 or f.getlength(s) + 12 <= W - 100:
            break
        sz -= 2
    lay = Image.new("RGBA", (W, size * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    tw = d.textlength(s, font=f)
    x = (W - tw) / 2
    d.text(
        (x, 4 + 6),
        s,
        font=f,
        fill=(0, 0, 0, 150),
        stroke_width=6,
        stroke_fill=(0, 0, 0, 150),
    )
    d.text((x, 4), s, font=f, fill=col, stroke_width=6, stroke_fill=(40, 22, 60))
    if a < 1:
        lay.putalpha(lay.getchannel("A").point(lambda v: int(v * a)))
    frame.alpha_composite(lay, (0, y))


def fadein(t, a, b, d=0.4):
    if t < a or t > b:
        return 0
    return min(1, (t - a) / d, (b - t) / d)


# ---------------- pós: bloom, scanline leve, grão ----------------
_scan = None


def post(fr, t, n, TOTAL, FLASH):
    global _scan
    rgb = fr.convert("RGB")
    small = rgb.resize((W // 4, H // 4), Image.BILINEAR)
    hi = small.point(lambda v: max(0, v - 185) * 3)
    bl = hi.filter(ImageFilter.GaussianBlur(10)).resize((W, H), Image.BILINEAR)
    rgb = ImageChops.add(rgb, ImageEnhance.Brightness(bl).enhance(0.55))
    a = np.asarray(rgb).astype(np.int16)
    if _scan is None:
        sc = np.ones((H, 1, 1), np.float32)
        sc[::3] = 0.955
        _scan = sc
    rnd = np.random.default_rng(n % 12)
    a = a * _scan + rnd.normal(0, 3.2, (H, W, 1))
    f = 1.0
    if t < 0.6:
        f = t / 0.6
    if t > TOTAL - 1.4:
        f = max(0, (TOTAL - t) / 1.4)
    a = a * f
    for ct, dur in FLASH.items():
        if ct <= t < ct + dur:
            a = a + (255 - a) * (1 - (t - ct) / dur)
    return np.clip(a, 0, 255).astype(np.uint8)


_celc = {}


def celimg(p):
    """Carrega uma folha/cel; se o fundo for cinza liso (#808080), recorta por chroma key e corta na caixa do personagem."""
    if p in _celc:
        return _celc[p]
    alt = p[:-4] + "_alpha.png"
    if os.path.exists(alt):
        c = Image.open(alt).convert("RGBA")
    else:
        c = Image.open(p).convert("RGBA")
        a = np.asarray(c).astype(np.int16)
        # cor do fundo = mediana da borda (nem sempre é #808080 exato)
        borda = np.concatenate(
            [
                a[:4, :, :3].reshape(-1, 3),
                a[-4:, :, :3].reshape(-1, 3),
                a[:, :4, :3].reshape(-1, 3),
                a[:, -4:, :3].reshape(-1, 3),
            ]
        )
        bg = np.median(borda, axis=0).astype(np.int16)
        d = np.abs(a[..., :3] - bg).max(axis=2)
        al = np.clip((d - 10) * 16, 0, 255).astype(np.uint8)
        al = np.minimum(al, a[..., 3].astype(np.uint8))
        c.putalpha(Image.fromarray(al).filter(ImageFilter.MinFilter(3)))
    bb = c.getchannel("A").getbbox()
    if bb:
        c = c.crop(bb)
    _celc[p] = c
    return c


# ---- atalhos de plano ----
def pan(path, u, c0, c1, z0, z1, e=True):
    b = img(path)
    sw, sh = b.size
    k = ease(u) if e else u
    return cam(
        b, sw * lerp(c0[0], c1[0], k), sh * lerp(c0[1], c1[1], k), lerp(z0, z1, k)
    ).convert("RGBA")


def sweep(fr, t, t0, dur, col=(255, 244, 214), a=55, rev=False):
    s = (t - t0) / dur
    if not 0 <= s <= 1:
        return
    band = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(band)
    bx = lerp(W * 1.4, -W * 0.6, s) if rev else lerp(-W * 0.6, W * 1.4, s)
    d.polygon([(bx, 0), (bx + 240, 0), (bx + 240 - 700, H), (bx - 700, H)], fill=a)
    band = band.filter(ImageFilter.GaussianBlur(50))
    L = Image.new("RGBA", (W, H), col + (0,))
    L.putalpha(band)
    fr.alpha_composite(L)


def lights(fr, t, seed, n, y0, y1, col=(255, 200, 120), r=80):
    rnd = random.Random(seed)
    for k in range(n):
        glow_at(
            fr,
            rnd.uniform(60, W - 60),
            rnd.uniform(y0, y1),
            r,
            col,
            0.25 + 0.15 * math.sin(t * 6 + k),
        )


def glints(fr, t, seed, n, area):
    rnd = random.Random(seed)
    d = ImageDraw.Draw(fr)
    for k in range(n):
        x = rnd.uniform(area[0], area[2])
        y = rnd.uniform(area[1], area[3])
        tw = max(0, math.sin(t * rnd.uniform(2, 5) + k)) ** 3
        r = 3 + 14 * tw
        d.line((x - r, y, x + r, y), fill=(255, 255, 255, int(230 * tw)), width=3)
        d.line((x, y - r, x, y + r), fill=(255, 255, 255, int(230 * tw)), width=3)


def god_rays(fr, t, sx, sy, a=1.0):
    m = rays_layer().rotate(t * 3.0, Image.BILINEAR)
    pulse = (0.75 + 0.25 * math.sin(t * 2.2)) * a
    m = m.point(lambda v: int(v * pulse))
    lay = Image.new("RGBA", m.size, (255, 240, 200, 0))
    lay.putalpha(m)
    fr.alpha_composite(lay, (int(sx - m.width / 2), int(sy - m.height / 2)))
    glow_at(fr, sx, sy, 260 + 40 * math.sin(t * 2.2), (255, 248, 220), 0.95 * a)


def endcard(fr, t, cart, total, lines):
    """lines: lista de (texto, tamanho, cor 'g'|'w'). Empilha a partir de y=280."""
    if t > cart:
        k = min(1, (t - cart) / 0.6)
        hh = 300 + 90 * len(lines)
        top = Image.new("RGBA", (W, hh), (30, 16, 50, 0))
        m = (
            Image.linear_gradient("L")
            .resize((W, hh))
            .point(lambda v: int((255 - v) * 0.6 * k))
        )
        top.putalpha(m)
        fr.alpha_composite(top, (0, 0))
    y = 280
    for j, (s, size, c) in enumerate(lines):
        col = (255, 210, 72) if c == "g" else (255, 255, 255)
        last = j == len(lines) - 1
        text(fr, s, size, y, col, fadein(t, cart + (0.8 if last else 0), total - 0.5))
        y += int(size * 1.2) + (16 if last or j == 0 else 0)


def title(fr, t, lines):
    y = 280
    for j, (s, size, c) in enumerate(lines):
        text(
            fr,
            s,
            size,
            y,
            (255, 210, 72) if c == "g" else (255, 255, 255),
            fadein(t, 0.3, 3.8),
        )
        y += int(size * 1.2)


def shot_of(cuts, t):
    for i in range(len(cuts) - 1):
        if cuts[i] <= t < cuts[i + 1]:
            return i, (t - cuts[i]) / (cuts[i + 1] - cuts[i])
    return len(cuts) - 2, 1.0


def fake_tempos(roteiro, out):
    import re

    tx = open(roteiro).read()
    rows = re.findall(r"^\| (L\d+\w?) \|[^|]*\|[^|]*\| ([^|]+) \|", tx, re.M)
    x = 0.8
    F = {}
    for lid, s in rows:
        d = len(s.split()) * 0.42
        F[lid] = {"ini": round(x, 2), "fim": round(x + d, 2)}
        x += d + 1.0
    json.dump(
        {"falas": F, "duracao_total": round(x + 7, 2), "PROVISORIO": True},
        open(out, "w"),
        indent=1,
    )


# ---------------- driver genérico ----------------
import json, importlib.util


def load_ep(path):
    spec = importlib.util.spec_from_file_location("ep", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def cuts_from(tempos, groups):
    """groups: lista de listas de falas por plano. Corte no meio da pausa entre a última fala de um plano e a primeira do seguinte."""
    f = tempos["falas"] if "falas" in tempos else tempos
    cuts = [0.0]
    for g0, g1 in zip(groups, groups[1:]):
        cuts.append(round((f[g0[-1]]["fim"] + f[g1[0]]["ini"]) / 2, 3))
    return cuts


def main():
    ep = load_ep(sys.argv[1])
    mode = sys.argv[2]
    total = ep.TOTAL

    def frame(t):
        n = int(round(t * FPS))
        return post(ep.render(t), t, n, total, ep.FLASH)

    if mode == "still":
        for ts in sys.argv[3:]:
            Image.fromarray(frame(float(ts))).save(
                f"{ep.OUT}/still_{ts}.jpg", quality=88
            )
        return
    a, b, outp = int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    p = subprocess.Popen(
        [
            "ffmpeg",
            "-y",
            "-loglevel",
            "error",
            "-f",
            "rawvideo",
            "-pix_fmt",
            "rgb24",
            "-s",
            f"{W}x{H}",
            "-r",
            str(FPS),
            "-i",
            "-",
            "-c:v",
            "libx264",
            "-preset",
            "medium",
            "-crf",
            "15",
            "-pix_fmt",
            "yuv420p",
            outp,
        ],
        stdin=subprocess.PIPE,
    )
    for n in range(a, b):
        p.stdin.write(frame(n / FPS).tobytes())
    p.stdin.close()
    p.wait()


if __name__ == "__main__":
    main()
