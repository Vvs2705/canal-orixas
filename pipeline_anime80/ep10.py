# Ep. 10: A Criação, Parte 6: Ogum e o ferro que abre caminhos  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep10')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03'], ['L04', 'L05'], ['L06'], ['L07'], ['L08'], ['L09'], ['L10', 'L11'], ['L12']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L12']['fim'] + 0.4

TITLE = [('PARTE 6', 50, 'g'), ('OGUM E O FERRO', 66, 'w'), ('QUE ABRE', 66, 'w'), ('CAMINHOS', 66, 'w')]
END = [('NA PARTE 7', 50, 'g'), ('O DIA EM QUE', 66, 'w'), ('O CÉU SE AFASTOU', 66, 'w'), ('DA TERRA', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # A mata fechada   [L01, L02] · ~0,0 a 13,0 s (estimado)
        fr = pan(ROOT + 'episodios/ep08/anime80/arte/cenarios/B7_mata_fecha.png', u, (0.5, 0.3), (0.5, 0.65), 1.0, 1.6)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        particles(fr, t, 100, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 1:  # Os orixás diante do muro   [L03] · ~14,4 a 21,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep10/anime80/arte/cenarios/B2_orixas_diante.png', u, (0.3, 0.5), (0.55, 0.5), 1.1, 1.3)
        sweep(fr, t, CUTS[1] + 0.6, 2.0)
        particles(fr, t, 101, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 2:  # Cipós e galhos   [L04, L05] · ~21,7 a 33,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep10/anime80/arte/cenarios/B3_cipos_close.png', u, (0.5, 0.5), (0.45, 0.48), 1.2, 1.5)
        glints(fr, t, 102, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[2] + 0.6, 2.0)
    elif i == 3:  # Ogum se adianta   [L06] · ~34,2 a 40,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep10/anime80/arte/cenarios/B4_ogum_adianta.png', u, (0.5, 0.6), (0.55, 0.36), 1.12, 1.1)
        glints(fr, t, 103, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[3] + 0.6, 2.0)
    elif i == 4:  # O facão de ferro   [L07] · ~40,6 a 45,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep10/anime80/arte/cenarios/B5_ada_close.png', u, (0.6, 0.7), (0.6, 0.5), 1.1, 1.3)
        glints(fr, t, 104, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[4] + 0.6, 2.0)
    elif i == 5:  # O ferro corta o mato   [L08] · ~45,7 a 52,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep10/anime80/arte/cenarios/B6_golpe_cipos.png', u, (0.5, 0.5), (0.55, 0.45), 1.1, 1.35)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        sweep(fr, t, CUTS[5] + 0.6, 2.0)
    elif i == 6:  # Ogum abre a trilha   [L09] · ~52,6 a 58,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep10/anime80/arte/cenarios/B7_ogum_avanca.png', u, (0.5, 0.5), (0.5, 0.5), 1.3, 1.0)
        glints(fr, t, 106, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
    elif i == 7:  # O senhor do ferro   [L10, L11] · ~58,6 a 68,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep10/anime80/arte/cenarios/B8_ogum_parado.png', u, (0.42, 0.5), (0.58, 0.48), 1.05, 1.3)
        glints(fr, t, 107, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[7] + 0.6, 2.0)
    elif i == 8:  # O céu ainda está perto   [L12] · ~70,4 a 76,5 s (estimado), depois car
        fr = pan(ROOT + 'episodios/ep10/anime80/arte/cenarios/B9_trilha_horizonte.png', u, (0.5, 0.7), (0.5, 0.3), 1.3, 1.0)
        particles(fr, t, 108, 18, (0, 0, W, H), rise=25, size=(2, 4))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr
