# Ep. 53: Nações, Parte 2: Dan, a serpente do arco-íris  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep53')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03'], ['L04', 'L05'], ['L06', 'L07'], ['L08', 'L09'], ['L10'], ['L11', 'L12'], ['L13']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L13']['fim'] + 0.4

TITLE = [('NAÇÕES · PARTE 2', 50, 'g'), ('DAN, A SERPENTE', 66, 'w'), ('DO ARCO-ÍRIS', 66, 'w')]
END = [('NA PARTE 3', 50, 'g'), ('KAIALA, A SENHORA', 66, 'w'), ('DO MAR', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # A serpente que veste todas as cores   [L01, L02] · ~0,8 a 12,5 s (esti
        fr = pan(ROOT + 'episodios/ep53/anime80/arte/cenarios/B1_dan_circulo_ceu.png', u, (0.35, 0.42), (0.65, 0.48), 1.1, 1.3)
        particles(fr, t, 530, 24, (0, 0, W, H), rise=30, size=(2, 5))
        sweep(fr, t, CUTS[0] + 0.6, 2.0)
    elif i == 1:  # A nação dos voduns   [L03] · ~12,8 a 18,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep52/anime80/arte/cenarios/B2_savana_daome.png', u, (0.7, 0.52), (0.3, 0.55), 1.25, 1.25)
        particles(fr, t, 531, 24, (0, 0, W, H), rise=30, size=(2, 5))
        sweep(fr, t, CUTS[1] + 0.6, 2.0)
    elif i == 2:  # Dan sai do rio   [L04, L05] · ~20,3 a 34,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep53/anime80/arte/cenarios/B3_dan_rio_arcoiris.png', u, (0.5, 0.75), (0.5, 0.35), 1.1, 1.3)
        particles(fr, t, 532, 24, (0, 0, W, H), rise=30, size=(2, 5))
        glints(fr, t, 532, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[2] + 0.6, 2.0)
    elif i == 3:  # A serpente que abriu os rios   [L06, L07] · ~35,5 a 49,3 s (estimado)
        fr = pan(ROOT + 'episodios/ep52/anime80/arte/cenarios/B4_serpente_mawu.png', u, (0.6, 0.5), (0.35, 0.5), 1.15, 1.15)
        glints(fr, t, 533, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[3] + 0.6, 2.0)
    elif i == 4:  # O círculo que sustenta o mundo   [L08, L09] · ~50,7 a 61,5 s (estimado
        fr = pan(ROOT + 'episodios/ep52/anime80/arte/cenarios/B7_serpente_circulo.png', u, (0.66, 0.36), (0.66, 0.34), 1.1, 1.15)
        glow_at(fr, W * 0.5, H * 0.42, 420, (255, 238, 190), 0.25 + 0.1 * math.sin(t * 2))
        sweep(fr, t, CUTS[4] + 0.6, 2.0)
    elif i == 5:  # O símbolo do reino   [L10] · ~62,9 a 68,6 s (estimado)
        fr = pan(ROOT + 'episodios/ep53/anime80/arte/cenarios/B6_reino_muros_ocre.png', u, (0.45, 0.78), (0.5, 0.42), 1.05, 1.3)
        particles(fr, t, 535, 24, (0, 0, W, H), rise=30, size=(2, 5))
        sweep(fr, t, CUTS[5] + 0.6, 2.0)
    elif i == 6:  # A ponte entre as pessoas e os voduns   [L11, L12] · ~70,0 a 83,8 s (es
        fr = pan(ROOT + 'episodios/ep30/anime80/arte/cenarios/B5_arco_iris_chuva.png', u, (0.2, 0.7), (0.75, 0.35), 1.2, 1.2)
        particles(fr, t, 536, 24, (0, 0, W, H), rise=30, size=(2, 5))
        glints(fr, t, 536, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[6] + 0.6, 2.0)
    elif i == 7:  # O mar de outra nação   [L13] · ~85,2 a 91,3 s (estimado) + cartela
        fr = pan(ROOT + 'episodios/ep53/anime80/arte/cenarios/B8_mar_gancho.png', u, (0.5, 0.62), (0.5, 0.45), 1.25, 1.0)
        glints(fr, t, 537, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[7] + 0.6, 2.0)
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr
