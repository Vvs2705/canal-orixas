# Ep. 36: A Criação, Parte 19: O vento que espalhou as folhas  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep36')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05'], ['L06'], ['L07'], ['L08', 'L09'], ['L10'], ['L11'], ['L12']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L12']['fim'] + 0.4

TITLE = [('PARTE 19', 50, 'g'), ('O VENTO QUE', 66, 'w'), ('ESPALHOU', 66, 'w'), ('AS FOLHAS', 66, 'w')]
END = [('NA PARTE 20', 50, 'g'), ('OMOLU E A', 66, 'w'), ('PALHA', 66, 'w'), ('NA FESTA', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # A mata inteira balança   [L01, L02] · ~0,0 a 10,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep36/anime80/arte/cenarios/B1_mata_vento_poeira.png', u, (0.45, 0.75), (0.5, 0.4), 1.0, 1.3)
        glints(fr, t, 360, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
    elif i == 1:  # Os orixás e Oyá que chega   [L03, L04] · ~12,5 a 23,3 s (estimado)
        fr = pan(ROOT + 'episodios/ep36/anime80/arte/cenarios/B2_orixas_clareira_oya_chega.png', u, (0.35, 0.55), (0.6, 0.55), 1.1, 1.25)
        sweep(fr, t, CUTS[1] + 0.6, 2.0)
    elif i == 2:  # Oyá respira fundo   [L05] · ~23,7 a 28,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep36/anime80/arte/cenarios/B3_oya_respira.png', u, (0.4, 0.5), (0.4, 0.42), 1.1, 1.4)
        glints(fr, t, 362, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 3:  # A cabaça se abre   [L06] · ~28,8 a 34,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep36/anime80/arte/cenarios/B4_cabaca_abre.png', u, (0.4, 0.6), (0.42, 0.49), 1.0, 1.3)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        particles(fr, t, 363, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 4:  # O céu cheio de folhas   [L07] · ~34,8 a 40,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep36/anime80/arte/cenarios/B5_ceu_folhas_girando.png', u, (0.4, 0.45), (0.5, 0.5), 1.5, 1.0)
        glints(fr, t, 364, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        sweep(fr, t, CUTS[4] + 0.6, 2.0)
    elif i == 5:  # Orixás de braços abertos   [L08, L09] · ~41,2 a 52,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep36/anime80/arte/cenarios/B6_orixas_pegam_folhas.png', u, (0.25, 0.55), (0.7, 0.55), 1.15, 1.25)
        glints(fr, t, 365, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[5] + 0.6, 2.0)
    elif i == 6:  # Ossaim sorri   [L10] · ~53,2 a 61,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep36/anime80/arte/cenarios/B7_ossaim_sorri.png', u, (0.42, 0.55), (0.46, 0.5), 1.05, 1.15)
        glints(fr, t, 366, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
    elif i == 7:  # As folhas entre todos   [L11] · ~61,9 a 67,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep36/anime80/arte/cenarios/B8_folhas_pousam_orixas.png', u, (0.45, 0.6), (0.5, 0.5), 1.3, 1.0)
        glints(fr, t, 367, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[7] + 0.6, 2.0)
    elif i == 8:  # A festa ao longe e o vulto de palha   [L12] · ~69,3 a 74,5 s (estimado
        fr = pan(ROOT + 'episodios/ep36/anime80/arte/cenarios/B9_festa_longe_vulto_palha.png', u, (0.45, 0.5), (0.62, 0.52), 1.0, 1.4)
        sweep(fr, t, CUTS[8] + 0.6, 2.0)
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr
