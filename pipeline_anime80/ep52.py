# Ep. 52: Nações, Parte 1: A criação contada pelo povo Jeje  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep52')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07', 'L08', 'L09'], ['L10'], ['L11', 'L12'], ['L13']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L13']['fim'] + 0.4

TITLE = [('NAÇÕES · PARTE 1', 50, 'g'), ('A CRIAÇÃO CONTADA', 66, 'w'), ('PELO POVO JEJE', 66, 'w')]
END = [('NA PARTE 2', 50, 'g'), ('DAN, A SERPENTE', 66, 'w'), ('DO ARCO-ÍRIS', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # A mãe que ninguém viu   [L01, L02] · ~0,8 a 11,6 s (estimado)
        fr = pan(ROOT + 'episodios/ep52/anime80/arte/cenarios/B1_bruma_nana_buluku.png', u, (0.5, 0.5), (0.45, 0.48), 1.0, 1.4)
        glow_at(fr, W * 0.5, H * 0.42, 420, (255, 238, 190), 0.25 + 0.1 * math.sin(t * 2))
        particles(fr, t, 520, 24, (0, 0, W, H), rise=30, size=(2, 5))
    elif i == 1:  # A savana do Daomé   [L03, L04] · ~13,0 a 25,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep52/anime80/arte/cenarios/B2_savana_daome.png', u, (0.3, 0.55), (0.7, 0.52), 1.3, 1.3)
        particles(fr, t, 521, 24, (0, 0, W, H), rise=30, size=(2, 5))
        sweep(fr, t, CUTS[1] + 0.6, 2.0)
    elif i == 2:  # As luzes gêmeas   [L05, L06] · ~26,5 a 38,6 s (estimado)
        fr = pan(ROOT + 'episodios/ep52/anime80/arte/cenarios/B3_luzes_gemeas.png', u, (0.5, 0.7), (0.4, 0.4), 1.1, 1.4)
        particles(fr, t, 522, 24, (0, 0, W, H), rise=30, size=(2, 5))
        glints(fr, t, 522, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 3:  # A serpente que molda a terra   [L07, L08, L09] · ~40,0 a 55,0 s (estim
        fr = pan(ROOT + 'episodios/ep52/anime80/arte/cenarios/B4_serpente_mawu.png', u, (0.3, 0.6), (0.72, 0.55), 1.3, 1.3)
        glow_at(fr, W * 0.5, H * 0.42, 420, (255, 238, 190), 0.25 + 0.1 * math.sin(t * 2))
        glints(fr, t, 523, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[3] + 0.6, 2.0)
    elif i == 4:  # O barro que ganha cor   [L10] · ~56,4 a 61,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep52/anime80/arte/cenarios/B5_barro_cor_de_pele.png', u, (0.45, 0.4), (0.42, 0.42), 1.0, 1.1)
        glints(fr, t, 524, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 5:  # A terra pesada demais   [L11, L12] · ~62,6 a 72,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep52/anime80/arte/cenarios/B6_esfera_pesada.png', u, (0.35, 0.45), (0.6, 0.6), 1.05, 1.3)
        particles(fr, t, 525, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 6:  # O círculo sem fim   [L13] · ~73,5 a 78,7 s (estimado) + cartela
        fr = pan(ROOT + 'episodios/ep52/anime80/arte/cenarios/B7_serpente_circulo.png', u, (0.4, 0.6), (0.5, 0.5), 1.4, 1.0)
        glow_at(fr, W * 0.5, H * 0.42, 420, (255, 238, 190), 0.25 + 0.1 * math.sin(t * 2))
        sweep(fr, t, CUTS[6] + 0.6, 2.0)
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr
