# Ep. 32: A Criação, Parte 17: Oxóssi e o pássaro gigante  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep32')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07'], ['L08'], ['L09'], ['L10'], ['L11'], ['L12']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L12']['fim'] + 0.4

TITLE = [('PARTE 17', 50, 'g'), ('OXÓSSI E O', 66, 'w'), ('PÁSSARO', 66, 'w'), ('GIGANTE', 66, 'w')]
END = [('NA PARTE 18', 50, 'g'), ('OSSAIM E O', 66, 'w'), ('SEGREDO', 66, 'w'), ('DAS FOLHAS', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # A sombra sobre a cidade   [L01, L02] · ~0,0 a 12,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep32/anime80/arte/cenarios/B1_sombra_cidade.png', u, (0.5, 0.85), (0.5, 0.3), 1.2, 1.05)
        glints(fr, t, 320, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 1:  # A festa na praça   [L03, L04] · ~14,3 a 25,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep32/anime80/arte/cenarios/B2_praca_festa.png', u, (0.6, 0.3), (0.4, 0.6), 1.1, 1.25)
        glints(fr, t, 321, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[1] + 0.6, 2.0)
    elif i == 2:  # O pássaro no telhado   [L05, L06] · ~25,8 a 38,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep32/anime80/arte/cenarios/B3_passaro_palacio.png', u, (0.45, 0.7), (0.5, 0.3), 1.1, 1.3)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        particles(fr, t, 322, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 3:  # Os caçadores famosos   [L07] · ~39,2 a 45,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep32/anime80/arte/cenarios/B4_cacadores_fila.png', u, (0.2, 0.55), (0.75, 0.55), 1.2, 1.2)
        glints(fr, t, 323, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[3] + 0.6, 2.0)
    elif i == 4:  # Cem flechas que não acertam   [L08] · ~46,0 a 51,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep32/anime80/arte/cenarios/B5_flechas_no_ceu.png', u, (0.25, 0.7), (0.7, 0.45), 1.2, 1.05)
        glints(fr, t, 324, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 5:  # Chega Oxóssi   [L09] · ~51,6 a 56,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep32/anime80/arte/cenarios/B6_oxossi_chega.png', u, (0.42, 0.55), (0.45, 0.44), 1.1, 1.25)
        sweep(fr, t, CUTS[5] + 0.6, 2.0)
    elif i == 6:  # A espera   [L10] · ~56,7 a 61,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep32/anime80/arte/cenarios/B7_oxossi_espera.png', u, (0.47, 0.5), (0.47, 0.47), 1.2, 1.3)
        particles(fr, t, 326, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 7:  # A flecha de luz   [L11] · ~62,3 a 68,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep32/anime80/arte/cenarios/B8_flecha_luz.png', u, (0.3, 0.75), (0.6, 0.35), 1.1, 1.2)
        glints(fr, t, 327, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
    elif i == 8:  # A festa volta, e a mata espera   [L12] · ~70,1 a 77,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep32/anime80/arte/cenarios/B9_praca_dourada_mata.png', u, (0.45, 0.75), (0.6, 0.3), 1.2, 1.05)
        glints(fr, t, 328, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[8] + 0.6, 2.0)
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr
