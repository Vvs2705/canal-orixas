# Ep. 4: A Criação, Parte 3: A disputa entre Obatalá e Oduduwa  (gerado por gen_ep01_05.py; imagens novas de docs/fila_ep01_05.json)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep04')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07'], ['L08'], ['L09', 'L10'], ['L11'], ['L12'], ['L13']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L13']['fim'] + 0.4

TITLE = [('PARTE 3', 50, 'g'), ('A DISPUTA ENTRE', 66, 'w'), ('OBATALÁ E', 66, 'w'), ('ODUDUWA', 66, 'w')]
END = [('NA PARTE 4', 50, 'g'), ('OS HUMANOS', 66, 'w'), ('DE BARRO', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # P1 [L01, L02]
        fr = pan(ROOT + 'episodios/ep04/anime80/arte/cenarios/B1_desperta.png', u, (0.45, 0.4), (0.45, 0.6), 1.15, 1.0)
        particles(fr, t, 40, 24, (0, 0, W, H), rise=30, size=(2, 5))
    elif i == 1:  # P2 [L03, L04]
        fr = pan(ROOT + 'episodios/ep04/anime80/arte/cenarios/B2_oduduwa_ife.png', u, (0.5, 0.3), (0.5, 0.6), 1.1, 1.1)
        particles(fr, t, 41, 24, (0, 0, W, H), rise=30, size=(2, 5))
        text(fr, 'ODUDUWA', 64, 1560, (255, 210, 72), fadein(t, CUTS[1] + 0.6, CUTS[1] + 4.2))
    elif i == 2:  # P3 [L05, L06]
        fr = pan(ROOT + 'episodios/ep04/anime80/arte/cenarios/B3_obatala_fala.png', u, (0.45, 0.48), (0.42, 0.44), 1.0, 1.12)
        particles(fr, t, 42, 24, (0, 0, W, H), rise=30, size=(2, 5))
    elif i == 3:  # P4 [L07]
        fr = pan(ROOT + 'episodios/ep04/anime80/arte/cenarios/B4_oduduwa_fala.png', u, (0.62, 0.45), (0.62, 0.42), 1.3, 1.3)
        particles(fr, t, 43, 24, (0, 0, W, H), rise=30, size=(2, 5))
    elif i == 4:  # P5 [L08]
        fr = pan(ROOT + 'episodios/ep04/anime80/arte/cenarios/B5_tensao.png', u, (0.46, 0.53), (0.48, 0.52), 1.45, 1.55)
        sweep(fr, t, CUTS[4] + 0.6, 2.0)
    elif i == 5:  # P6 [L09, L10]
        fr = pan(ROOT + 'episodios/ep04/anime80/arte/cenarios/B6_luz.png', u, (0.55, 0.55), (0.55, 0.45), 1.1, 1.2)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        text(fr, 'OLODUMARÊ', 64, 1560, (255, 210, 72), fadein(t, CUTS[5] + 0.6, CUTS[5] + 4.2))
    elif i == 6:  # P7 [L11]
        fr = pan(ROOT + 'episodios/ep04/anime80/arte/cenarios/B7_trono.png', u, (0.45, 0.5), (0.42, 0.45), 1.0, 1.12)
        glints(fr, t, 46, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 7:  # P8 [L12]
        fr = pan(ROOT + 'episodios/ep04/anime80/arte/cenarios/B8_maos_abertas.png', u, (0.45, 0.58), (0.45, 0.55), 1.15, 1.2)
        glow_at(fr, W * 0.5, H * 0.42, 420, (255, 238, 190), 0.25 + 0.1 * math.sin(t * 2))
    elif i == 8:  # P9 [L13]
        fr = pan(ROOT + 'episodios/ep04/anime80/arte/cenarios/B9_barro_vazio.png', u, (0.45, 0.58), (0.45, 0.55), 1.05, 1.12)
        particles(fr, t, 48, 24, (0, 0, W, H), rise=30, size=(2, 5))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr
