# Ep. 2: A Criação, Parte 2: O vinho de palma  (gerado por gen_ep01_05.py; imagens novas de docs/fila_ep01_05.json)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep02')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07'], ['L08'], ['L09', 'L10'], ['L11', 'L12'], ['L13']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L13']['fim'] + 0.4

TITLE = [('PARTE 2', 50, 'g'), ('O VINHO', 66, 'w'), ('DE PALMA', 66, 'w')]
END = [('NA PARTE 3', 50, 'g'), ('A DISPUTA ENTRE', 66, 'w'), ('OBATALÁ E', 66, 'w'), ('ODUDUWA', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # P1 [L01, L02]
        fr = pan(ROOT + 'episodios/ep02/anime80/arte/cenarios/N1_festa_obatala.png', u, (0.42, 0.5), (0.45, 0.45), 1.0, 1.15)
        particles(fr, t, 20, 24, (0, 0, W, H), rise=30, size=(2, 5))
    elif i == 1:  # P2 [L03, L04]
        fr = pan(ROOT + 'episodios/ep02/anime80/arte/cenarios/N2_obatala_dorme.png', u, (0.45, 0.5), (0.42, 0.45), 1.0, 1.15)
        particles(fr, t, 21, 24, (0, 0, W, H), rise=30, size=(2, 5))
    elif i == 2:  # P3 [L05, L06]
        fr = pan(ROOT + 'episodios/ep02/anime80/arte/cenarios/N3_oduduwa_concha.png', u, (0.45, 0.55), (0.45, 0.42), 1.0, 1.15)
        glints(fr, t, 22, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        text(fr, 'ODUDUWA', 64, 1560, (255, 210, 72), fadein(t, CUTS[2] + 0.6, CUTS[2] + 4.2))
    elif i == 3:  # P4 [L07]
        fr = pan(ROOT + 'episodios/ep02/anime80/arte/cenarios/N4_descida_corrente.png', u, (0.5, 0.3), (0.5, 0.6), 1.15, 1.15)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
    elif i == 4:  # P5 [L08]
        fr = pan(ROOT + 'episodios/ep54/anime80/arte/cenarios/B2_ondas_largas.png', u, (0.45, 0.5), (0.55, 0.5), 1.1, 1.2)
        particles(fr, t, 24, 24, (0, 0, W, H), rise=30, size=(2, 5))
    elif i == 5:  # P6 [L09, L10]
        fr = pan(ROOT + 'episodios/ep02/anime80/arte/cenarios/N6_terra_cai.png', u, (0.45, 0.5), (0.45, 0.45), 1.0, 1.12)
        particles(fr, t, 25, 24, (0, 0, W, H), rise=30, size=(2, 5))
    elif i == 6:  # P7 [L11, L12]
        fr = pan(ROOT + 'episodios/ep02/anime80/arte/cenarios/N7_galinha_cisca.png', u, (0.5, 0.5), (0.5, 0.45), 1.12, 1.0)
        glints(fr, t, 26, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        text(fr, 'IFÉ', 64, 1560, (255, 210, 72), fadein(t, CUTS[6] + 0.6, CUTS[6] + 4.2))
    elif i == 7:  # P8 [L13]
        fr = pan(ROOT + 'episodios/ep02/anime80/arte/cenarios/N9_obatala_dorme_close.png', u, (0.5, 0.3), (0.5, 0.3), 1.0, 1.06)
        particles(fr, t, 27, 24, (0, 0, W, H), rise=30, size=(2, 5))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr
