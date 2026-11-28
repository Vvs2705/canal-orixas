# Gera logo (800x800) e banner do YouTube (2560x1440) do canal "Contos Ancestrais".
# Só Pillow + arte já aprovada do canal (folhas C_*.png e cenários do Ep. 1). Sem créditos.
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

ARTE = sys.argv[1]          # pasta com C_*.png e cenários
FONTS = sys.argv[2]         # pasta com TitanOne.ttf e LilitaOne.ttf
OUT = sys.argv[3]
os.makedirs(OUT, exist_ok=True)

GOLD_T, GOLD_B = (255, 232, 120), (247, 160, 40)
WHITE, EDGE = (255, 255, 255), (30, 14, 40)


def F(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def cutout(p):
    c = Image.open(p).convert('RGBA'); a = np.asarray(c).astype(np.int16)
    # cor do fundo medida na borda de cada folha (nem todas são #808080 exato)
    borda = np.concatenate([a[:12, :, :3].reshape(-1, 3), a[:, :12, :3].reshape(-1, 3), a[:, -12:, :3].reshape(-1, 3)])
    key = np.median(borda, axis=0)
    d = np.abs(a[..., :3] - key).max(axis=2)
    al = np.clip((d - 11) * 15, 0, 255).astype(np.uint8)
    c.putalpha(Image.fromarray(al).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.6)))
    return c.crop(c.getchannel('A').getbbox())


def cover(img, W, H, cx=0.5, cy=0.5, zoom=1.0):
    sw, sh = img.size; s = max(W / sw, H / sh) * zoom
    w, h = W / s, H / s
    x0 = min(max(sw * cx - w / 2, 0), sw - w); y0 = min(max(sh * cy - h / 2, 0), sh - h)
    return img.transform((W, H), Image.EXTENT, (x0, y0, x0 + w, y0 + h), Image.BICUBIC)


def vgrad(w, h, top, bot):
    g = np.linspace(0, 1, h)[:, None, None]
    arr = (np.array(top)[None, None, :] * (1 - g) + np.array(bot)[None, None, :] * g)
    arr = np.repeat(arr, w, axis=1).astype(np.uint8)
    return Image.fromarray(arr, 'RGB')


def title(canvas, s, font, cx, y, fill='gold', stroke=14, shadow=(8, 12), glow=True, track=0):
    """Texto com contorno escuro, sombra, brilho e preenchimento em degradê (estilo título de anime 80)."""
    d0 = ImageDraw.Draw(Image.new('L', (1, 1)))
    # largura com espaçamento
    ws = [d0.textlength(ch, font=font) for ch in s]
    tw = sum(ws) + track * (len(s) - 1)
    asc, desc = font.getmetrics(); th = asc + desc
    pad = stroke * 3 + 40
    W, H = int(tw + 2 * pad), int(th + 2 * pad)
    def draw_mask(sw):
        m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m); x = pad
        for ch, w in zip(s, ws):
            d.text((x, pad), ch, font=font, fill=255, stroke_width=sw, stroke_fill=255); x += w + track
        return m
    inner = draw_mask(0); outer = draw_mask(stroke)
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    if glow:
        gl = outer.filter(ImageFilter.GaussianBlur(stroke * 1.6)).point(lambda v: int(v * 0.55))
        layer.paste(Image.new('RGBA', (W, H), (255, 240, 200, 255)), (0, 0), gl)
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    sh.paste(Image.new('RGBA', (W, H), (30, 14, 40, 150)), shadow, outer)
    layer.alpha_composite(sh)
    layer.paste(Image.new('RGBA', (W, H), EDGE + (255,)), (0, 0), outer)
    if fill == 'gold':
        top = pad + asc * 0.18; bot = pad + asc * 1.02
        g = np.clip((np.arange(H) - top) / (bot - top), 0, 1)[:, None, None]
        arr = np.array(GOLD_T)[None, None] * (1 - g) + np.array(GOLD_B)[None, None] * g
        grad = Image.fromarray(np.repeat(arr, W, axis=1).astype(np.uint8), 'RGB').convert('RGBA')
        layer.paste(grad, (0, 0), inner)
        # faixa de brilho no alto das letras (toque anime 80)
        hl = Image.new('L', (W, H), 0); ImageDraw.Draw(hl).rectangle([0, 0, W, int(pad + asc * 0.42)], fill=110)
        hl = Image.fromarray(np.minimum(np.asarray(hl), np.asarray(inner.filter(ImageFilter.MinFilter(5)))))
        layer.paste(Image.new('RGBA', (W, H), (255, 252, 230, 255)), (0, 0), hl)
    else:
        layer.paste(Image.new('RGBA', (W, H), fill + (255,)), (0, 0), inner)
    canvas.alpha_composite(layer, (int(cx - W / 2), int(y - pad)))
    return th


def place(canvas, cel, cx, top, h, shade=0.0):
    s = h / cel.height; c = cel.resize((int(cel.width * s), int(h)), Image.LANCZOS)
    if shade:
        c = Image.merge('RGBA', (*ImageEnhance.Brightness(c.convert('RGB')).enhance(1 - shade).split(), c.getchannel('A')))
    # contorno de luz (rim) para separar do céu
    a = c.getchannel('A'); rim = a.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(6))
    glow = Image.new('RGBA', c.size, (255, 244, 214, 0)); glow.putalpha(rim.point(lambda v: int(v * 0.6)))
    x, y = int(cx - c.width / 2), int(top)
    for lay in (glow, c):  # paste num quadro do tamanho da tela (aceita x negativo)
        full = Image.new('RGBA', canvas.size, (0, 0, 0, 0)); full.paste(lay, (x, y)); canvas.alpha_composite(full)


# ------------------------------------------------------------------ LOGO 800x800
def logo():
    S = 1600  # desenha em 2x e reduz
    bg = Image.open(os.path.join(ARTE, 'B3_luz.png')).convert('RGB')
    im = cover(bg, S, S, 0.5, 0.18, 1.35).convert('RGBA')
    im = Image.merge('RGBA', (*ImageEnhance.Color(im.convert('RGB')).enhance(1.15).split(), im.getchannel('A')))
    # leve escurecimento quente no meio-baixo para o texto ler (sem ficar sombrio)
    m = Image.new('L', (S, S), 0); ImageDraw.Draw(m).ellipse([150, 520, S - 150, S - 260], fill=120)
    m = m.filter(ImageFilter.GaussianBlur(160))
    im.paste(Image.new('RGBA', (S, S), (120, 50, 70, 255)), (0, 0), m)
    # anel dourado (fica dentro do círculo do YouTube)
    ring = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(ring)
    d.ellipse([28, 28, S - 28, S - 28], outline=EDGE + (255,), width=34)
    d.ellipse([40, 40, S - 40, S - 40], outline=(255, 210, 72, 255), width=16)
    im.alpha_composite(ring)
    title(im, 'CONTOS', F('TitanOne.ttf', 300), S / 2, 470, stroke=24, shadow=(12, 18))
    title(im, 'ANCESTRAIS', F('TitanOne.ttf', 158), S / 2, 860, fill=WHITE, stroke=18, shadow=(8, 12), glow=False)
    out = im.convert('RGB').resize((800, 800), Image.LANCZOS)
    out.save(os.path.join(OUT, 'logo_contos_ancestrais_800.png'))
    # prévia redonda pequena (como aparece no YouTube)
    p = out.resize((98, 98), Image.LANCZOS); mk = Image.new('L', (98, 98), 0); ImageDraw.Draw(mk).ellipse([0, 0, 97, 97], fill=255)
    pv = Image.new('RGB', (98, 98), (255, 255, 255)); pv.paste(p, (0, 0), mk); pv.save(os.path.join(OUT, '_previa_logo_98.png'))


# ------------------------------------------------------------------ BANNER 2560x1440
def banner():
    W, H = 2560, 1440
    bg = Image.open(os.path.join(ARTE, 'B5_borda.png')).convert('RGB')
    im = cover(bg, W, H, 0.5, 0.30, 1.0).convert('RGBA')
    # luz quente atrás do título
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).ellipse([780, 380, 1780, 1060], fill=150)
    im.paste(Image.new('RGBA', (W, H), (255, 236, 190, 255)), (0, 0), m.filter(ImageFilter.GaussianBlur(140)))
    # Elenco (folhas aprovadas, cores das referências públicas). Fileira de trás primeiro.
    L = lambda n: cutout(os.path.join(ARTE, f'C_{n}.png'))
    band_top = 508  # faixa visível no computador: y 508..931
    back = [('oxossi', 215, 1500), ('ogum', 400, 1560), ('xango', 2100, 1560), ('oya', 2300, 1500)]
    front = [('exu', 60, 1600, 150), ('obatala', 860, 1720, 70), ('iemanja', 1790, 1640, 150), ('oxum', 2490, 1600, 150)]
    for n, cx, h in back:
        place(im, L(n), cx, band_top + 20, h, shade=0.06)
    for n, cx, h, dy in front:
        place(im, L(n), cx, band_top + dy, h)
    # título dentro da área segura 1546x423 (x 507..2053, y 508..931)
    cx = W / 2
    title(im, 'CONTOS ANCESTRAIS', F('TitanOne.ttf', 128), cx, 560, stroke=16, shadow=(8, 12))
    title(im, 'HISTÓRIAS DO CANDOMBLÉ E DA UMBANDA', F('LilitaOne.ttf', 60), cx, 760, fill=WHITE, stroke=10, shadow=(5, 8), glow=False, track=4)
    title(im, 'A Criação  •  Origens  •  Nações  •  Dúvidas', F('LilitaOne.ttf', 50), cx, 850, fill=(255, 226, 120), stroke=9, shadow=(4, 6), glow=False)
    im.convert('RGB').save(os.path.join(OUT, 'banner_youtube_2560x1440.png'))
    # prévias: como aparece no celular (1546x423) e no computador (2560x423)
    im.convert('RGB').crop((507, 508, 2053, 931)).save(os.path.join(OUT, '_previa_banner_celular.png'))
    im.convert('RGB').crop((0, 508, 2560, 931)).save(os.path.join(OUT, '_previa_banner_computador.png'))


logo(); banner()
