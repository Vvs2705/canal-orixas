# Ep. 34: A Criação, Parte 18: Ossaim e o segredo das folhas  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep34')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03'], ['L04', 'L05'], ['L06'], ['L07'], ['L08'], ['L09'], ['L10', 'L11'], ['L12']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L12']['fim'] + 0.4

TITLE = [('PARTE 18', 50, 'g'), ('OSSAIM E O', 66, 'w'), ('SEGREDO', 66, 'w'), ('DAS FOLHAS', 66, 'w')]
END = [('NA PARTE 19', 50, 'g'), ('O VENTO QUE', 66, 'w'), ('ESPALHOU', 66, 'w'), ('AS FOLHAS', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # A mata das folhas   [L01, L02] · ~0,0 a 13,0 s (estimado)
        fr = pan(ROOT + 'episodios/ep34/anime80/arte/cenarios/B1_mata_folhas_brilham.png', u, (0.3, 0.4), (0.65, 0.55), 1.2, 1.2)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        particles(fr, t, 340, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 1:  # Uma cura, uma coragem   [L03] · ~14,7 a 20,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep34/anime80/arte/cenarios/B2_duas_folhas.png', u, (0.3, 0.47), (0.65, 0.43), 1.1, 1.4)
        glints(fr, t, 341, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 2:  # Ossaim escuta a folha   [L04, L05] · ~20,7 a 31,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep34/anime80/arte/cenarios/B3_ossaim_ouve.png', u, (0.35, 0.5), (0.45, 0.45), 1.1, 1.3)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        particles(fr, t, 342, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 3:  # A cabaça das folhas   [L06] · ~32,3 a 38,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep34/anime80/arte/cenarios/B4_ossaim_cabaca.png', u, (0.4, 0.6), (0.45, 0.42), 1.2, 1.25)
        glints(fr, t, 343, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
    elif i == 4:  # No alto da árvore   [L07] · ~38,7 a 43,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep34/anime80/arte/cenarios/B5_cabaca_alta.png', u, (0.35, 0.85), (0.5, 0.25), 1.05, 1.35)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        particles(fr, t, 344, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 5:  # Os orixás na clareira   [L08] · ~43,9 a 48,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep34/anime80/arte/cenarios/B6_orixas_clareira.png', u, (0.5, 0.6), (0.4, 0.5), 1.05, 1.25)
        glints(fr, t, 345, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
    elif i == 6:  # Ossaim responde   [L09] · ~48,5 a 55,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep34/anime80/arte/cenarios/B7_ossaim_nega.png', u, (0.4, 0.5), (0.4, 0.45), 1.15, 1.3)
        particles(fr, t, 346, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 7:  # Rostos inquietos   [L10, L11] · ~55,4 a 67,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep34/anime80/arte/cenarios/B8_orixas_inquietos.png', u, (0.25, 0.5), (0.55, 0.45), 1.25, 1.3)
        glints(fr, t, 347, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[7] + 0.6, 2.0)
    elif i == 8:  # Um vento a caminho   [L12] · ~68,8 a 74,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep34/anime80/arte/cenarios/B9_mata_vento_folha.png', u, (0.4, 0.75), (0.55, 0.3), 1.15, 1.0)
        sweep(fr, t, CUTS[8] + 0.6, 2.0)
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr
