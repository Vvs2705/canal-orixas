# Gera epNN.py (rascunho de animação) a partir de episodios/epNN/texto/decupagem_anime80.md
# uso: python3 gen_ep.py NN [NN ...]   -> escreve episodios/epNN/anime80/scripts/epNN.py
import re, json, sys, os, glob
import os as _o
PF = _o.environ.get('BASE', _o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)))).replace('\\', '/') + '/'
FILA = json.load(open(PF + 'docs/fila_imagens.json', encoding='utf-8'))
IDX = {}
for it in FILA:
    for a in (it['arquivo'] if isinstance(it['arquivo'], list) else [it['arquivo']]): IDX.setdefault(os.path.basename(a), a)

def num(s): return float(s.replace(',', '.'))

def parse_cam(line, k):
    """Devolve (c0, c1, z0, z1) a partir da descrição livre da câmera."""
    L = line.split(':', 1)[1] if ':' in line else line
    L = re.sub(r'(\d),(\d)', r'\1.\2', L)
    m = re.search(r'pan\(img, u, \(([\d.]+), ([\d.]+)\), \(([\d.]+), ([\d.]+)\), ([\d.]+), ([\d.]+)', L)
    if m:
        a = list(map(float, m.groups())); return (a[0], a[1]), (a[2], a[3]), a[4], a[5]
    tri = re.findall(r'([01]\.\d+|[01])\s*,\s*([01]\.\d+|[01])\s*,\s*(?:zoom\s*)?([\d.]+)', L)
    if len(tri) >= 2:
        a, b = [tuple(map(float, x)) for x in tri[:2]]
        z0, z1 = max(1.0, a[2]), max(1.0, b[2])
        if a[:2] == b[:2] and z0 == z1: z1 = z0 + 0.06
        return (a[0], a[1]), (b[0], b[1]), z0, z1
    pairs = [(float(x), float(y)) for x, y in re.findall(r'\(\s*([01]\.\d+)\s*,\s*([01]\.\d+)', L)]
    zs = re.findall(r'zoom\s*([\d.]+)(?:\s*(?:a|→|->)\s*([\d.]+))?', L)
    c0 = c1 = (0.5, 0.5)
    if len(pairs) >= 2: c0, c1 = pairs[0], pairs[1]
    elif len(pairs) == 1: c0 = c1 = pairs[0]
    mx = re.search(r'\bx\s*([01]\.\d+)\s*(?:a|→)\s*([01]\.\d+)', L); my = re.search(r'\bcy\s*([01]\.\d+)\s*(?:a|→)\s*([01]\.\d+)', L)
    if mx: c0, c1 = (float(mx.group(1)), c0[1]), (float(mx.group(2)), c1[1])
    if my: c0, c1 = (c0[0], float(my.group(1))), (c1[0], float(my.group(2)))
    else:
        my1 = re.search(r'\bcy\s*([01]\.\d+)', L)
        if my1 and not pairs: c0 = (c0[0], float(my1.group(1))); c1 = (c1[0], float(my1.group(1)))
    # inline "(0.4, 0.7, zoom 1.3) → (0.5, 0.4, zoom 1.0)"
    zin = re.findall(r'zoom\s*([\d.]+)\)', L)
    if len(zin) >= 2: return c0, c1, float(zin[0]), float(zin[1])
    if zs:
        z0 = float(zs[0][0]); z1 = float(zs[0][1]) if zs[0][1] else z0
        if len(zs) > 1 and not zs[0][1]: z1 = float(zs[1][0])
    else:
        z0, z1 = (1.0, 1.12) if k % 2 == 0 else (1.12, 1.02)
    if c0 == c1 and z0 == z1: z1 = z0 + 0.06
    return c0, c1, max(1.0, z0), max(1.0, z1)

def resolve(line, ep):
    names = re.findall(r'([\w/.\-]*?(B\d+\w*?|N\d+\w*?|\w+)\.png)', line)
    if not names: return None, None
    first = names[0][0]; base = os.path.basename(first)
    cel = None
    mc = re.search(r'CEL(?: NOVA)?\s*`?([\w/.\-]+\.png)', line)
    if mc: cel = os.path.basename(mc.group(1))
    if base.startswith('C_') and len(names) > 1 and not cel:
        pass
    if base in IDX: path = IDX[base]
    else:
        m = re.search(r'(ep\d\d)/anime80', first)
        path = f'episodios/{m.group(1)}/anime80/arte/cenarios/{base}' if m else f'episodios/ep{ep:02d}/anime80/arte/cenarios/{base}'
    cpath = None
    if cel:
        cpath = IDX.get(cel[:-10] + '.png' if cel.endswith('_alpha.png') else cel) or next((p for p in glob.glob(PF + f'episodios/*/anime80/arte/cenarios/{cel}')), f'episodios/ep{ep:02d}/anime80/arte/cenarios/{cel}')
        cpath = cpath.replace(PF, '')
    return path, cpath

def quoted(s): return re.findall(r'"([^"]+)"', s)

def wrap(s, n=17):
    out, cur = [], ''
    for w in s.split():
        if cur and len(cur) + 1 + len(w) > n: out.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    if cur: out.append(cur)
    return out

def card_lines(q, endcard=False):
    parts = []
    for x in q: parts += [p.strip() for p in x.split('/') if p.strip()]
    lines = []
    for j, p in enumerate(parts):
        gold = j == 0 or p.startswith('SIGA') or p.startswith('NA PARTE') or p.startswith('ORIGENS') or p.startswith('PARTE')
        size = 50 if gold and j == 0 else (44 if p.startswith('SIGA') else 66)
        for w in (wrap(p) if not gold else [p]): lines.append((w, size, 'g' if gold else 'w'))
    return lines

FX = {
    'glow_at': "    glow_at(fr, W * 0.5, H * 0.42, 420, (255, 238, 190), 0.25 + 0.1 * math.sin(t * 2))\n",
    'particles': "    particles(fr, t, {seed}, 24, (0, 0, W, H), rise=30, size=(2, 5))\n",
    'glints': "    glints(fr, t, {seed}, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))\n",
    'god_rays': "    god_rays(fr, t, W * 0.5, H * 0.14, 0.7)\n",
    'sweep': "    sweep(fr, t, CUTS[{i}] + 0.6, 2.0)\n",
}

def gen(ep):
    src = next(p for p in [PF + f'episodios/ep{ep:02d}/texto/decupagem_anime80.md', PF + f'docs/decupagens/ep{ep:02d}_decupagem_anime80.md'] if os.path.exists(p))
    tx = open(src, encoding='utf-8').read()
    title = re.sub(r'^Decupagem anime80[^,:]*[,:]\s*', '', tx.splitlines()[0].lstrip('# ').strip())
    mg = re.search(r'GROUPS\s*=\s*(\[.*?\]\])', tx, re.S)
    shots = re.split(r'\n### P\d+', tx)[1:]
    groups = eval(mg.group(1)) if mg else None
    plans = []
    for k, s in enumerate(shots):
        head = s.split('\n', 1)[0]
        falas = re.findall(r'L\d+\w?', head)
        im = re.search(r'^\**Imagem:?\**\s*(.*)$', s, re.M)
        cm = re.search(r'^Câmera[^\n]*$', s, re.M)
        fx = re.search(r'^Luz e efeitos:(.*)$', s, re.M)
        path, cpath = resolve(im.group(1), ep) if im else (None, None)
        if path is None and plans: path = plans[-1]['img']
        c0, c1, z0, z1 = parse_cam(cm.group(0), k) if cm else ((0.5, 0.5), (0.5, 0.45), 1.0, 1.12)
        plans.append(dict(head=head.strip(' ,'), falas=falas, img=path, cel=cpath, cam=(c0, c1, z0, z1), fx=fx.group(1) if fx else ''))
    if not groups: groups = [p['falas'] for p in plans]
    sec4 = re.search(r'## 4\. Cartelas(.*?)\n(?:## |### |---)', tx, re.S).group(1)
    ab = re.search(r'^- Abertura.*$', sec4, re.M); fi = re.search(r'^- Final.*$', sec4, re.M)
    fl = re.search(r'\(linhas: (.*?)\)', fi.group(0)) if fi else None
    tl = card_lines(quoted(ab.group(0))) if ab else []
    el = card_lines(quoted(fl.group(1) if fl else fi.group(0).split(':', 1)[1])) if fi else []
    nomes = re.findall(r'Legenda dourada[^"\n]*"([^"]+)"[^\n]*?\(no P(\d+)', sec4)
    last = groups[-1][-1]
    o = [f'# Ep. {ep}: {title}  (gerado de decupagem_anime80.md por gen_ep.py; revisar)\n',
         'import os, json, math, random\nfrom animelib import *\n\n',
         f"ROOT = os.environ.get('ROOT', '/tmp/art/')\nOUT = os.environ.get('OUT', '/tmp/ep{ep:02d}')\n",
         f"TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))\n",
         "F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS\n",
         "TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))\n",
         f"GROUPS = {groups!r}\n", "CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]\nFLASH = {}\n",
         f"CARTELA = F['{last}']['fim'] + 0.4\n\n",
         f"TITLE = {tl!r}\nEND = {el!r}\n\n", "def render(t):\n    i, u = shot_of(CUTS, t)\n"]
    for i, p in enumerate(plans[:len(groups)]):
        c0, c1, z0, z1 = p['cam']
        o.append(f"    {'if' if i == 0 else 'elif'} i == {i}:  # {p['head'][:70]}\n")
        o.append(f"        fr = pan(ROOT + '{p['img']}', u, ({c0[0]}, {c0[1]}), ({c1[0]}, {c1[1]}), {z0}, {z1})\n")
        if p['cel']:
            o.append(f"        cel(fr, fr, celimg(ROOT + '{p['cel']}'), lerp(380, 560, u), 1700 - abs(math.sin(step12(t) * 3)) * 8, 1100)  # REVISAR posição\n")
        for key, code in FX.items():
            if key in p['fx'] or (key == 'god_rays' and 'raios' in p['fx']) or (key == 'sweep' and 'faixa de luz' in p['fx']):
                o.append('    ' + code.format(seed=ep * 10 + i, i=i))
        if not any(k in p['fx'] for k in FX): o.append(f"        particles(fr, t, {ep * 10 + i}, 18, (0, 0, W, H), rise=25, size=(2, 4))\n")
        for nome, pn in nomes:
            if int(pn) == i + 1: o.append(f"        text(fr, '{nome.upper()}', 64, 1560, (255, 210, 72), fadein(t, CUTS[{i}] + 0.6, CUTS[{i}] + 4.2))\n")
    o.append("    title(fr, t, TITLE)\n    endcard(fr, t, CARTELA, TOTAL, END)\n    return fr\n")
    dst = os.path.dirname(os.path.abspath(__file__)) + '/'
    open(dst + f'ep{ep:02d}.py', 'w', encoding='utf-8').write(''.join(o))
    return len(plans), len(groups)

if __name__ == '__main__':
    for a in sys.argv[1:]:
        try: print(a, gen(int(a)))
        except Exception as e: print(a, 'ERRO', repr(e))
